"""Generate the open clients' models and calls from the client API's description, `openapi.json`.

    python tools/codegen.py          # write them
    python tools/codegen.py --check  # exit 1 when any is stale

Python (`python/src/igni_artifacts_client/{models,api}.py`): a
Pydantic model per schema, and a `DocChainApi` with one async method per
operation. TypeScript (`typescript/src/{models,api}.ts`): an
interface per schema, and a `DocChainApi` with one method per operation.
An operation named `chain_*`, `graph_*` or `watches_*` is a method of `DocChainApi.chain`,
`.graph` or `.watches`, named by the rest (`chain_verify` is `dc.chain.verify`).
Both call one transport method the hand-written client provides. The
comment stream and the document room are hand-written beside them.
"""

from __future__ import annotations

from collections.abc import Callable
import json
import keyword
from pathlib import Path
import re
import sys
import textwrap
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DOCUMENT = ROOT / 'openapi.json'
PYTHON = ROOT / 'python' / 'src' / 'igni_artifacts_client'
TYPESCRIPT = ROOT / 'typescript' / 'src'
BANNER = 'GENERATED from openapi.json by tools/codegen.py; do not edit.'
#: Operations whose answer is not one JSON value: hand-written in each client.
HAND_WRITTEN = frozenset({'stream_comments', 'watches_stream'})
_REF = '#/components/schemas/'
#: Operation-name prefixes that are namespaces of the client, and what each holds.
NAMESPACES = {
    'chain': ('ChainApi', "A document's chain: its versions, sources, holds, drafts and staleness."),
    'graph': ('GraphApi', 'The documents graph: Cypher, search, relations and paths.'),
    'watches': ('WatchesApi', 'Watches: conditions over documents, and the events that tell whom they name.'),
}


def ref_name(schema: dict[str, Any]) -> str | None:
    ref = schema.get('$ref', '')
    return ref.removeprefix(_REF) if ref.startswith(_REF) else None


def camel(name: str) -> str:
    head, *rest = name.split('_')
    return head + ''.join(part[:1].upper() + part[1:] for part in rest)


def python_name(name: str) -> str:
    cleaned = re.sub(r'\W', '_', name)
    return f'{cleaned}_' if keyword.iskeyword(cleaned) or cleaned[:1].isdigit() else cleaned


def first_sentence(text: str) -> str:
    """The first sentence of a description, on one line."""
    flat = ' '.join((text or '').split())
    match = re.match(r'(.+?[.!?])(\s|$)', flat)
    return (match.group(1) if match else flat).rstrip()


def docstring(text: str, indent: str) -> list[str]:
    first = first_sentence(text).strip('"').replace('\\', '\\\\').replace('"""', "'''")
    if not first:
        return []
    lines = textwrap.wrap(first, width=110 - len(indent))
    if len(lines) == 1:
        return [f'{indent}"""{first}"""']
    return [f'{indent}"""{lines[0]}', *[f'{indent}{line}' for line in lines[1:]], f'{indent}"""']


def jsdoc(text: str, indent: str) -> list[str]:
    first = first_sentence(text).replace('*/', '* /')
    return [f'{indent}/** {first} */'] if first else []


def imports(module: str, names: list[str]) -> list[str]:
    # In the linter's order: case aside (`TypeList` after `TypedFields`).
    ordered = sorted(names, key=lambda name: (name.casefold(), name))
    return [f'from {module} import (', *[f'    {name},' for name in ordered], ')']


class Operation:
    """One operation of the document, as both clients call it."""

    def __init__(self, path: str, method: str, spec: dict[str, Any]) -> None:
        self.path = path
        self.method = method.upper()
        self.spec = spec
        self.name: str = spec['operationId']
        prefix, _, rest = self.name.partition('_')
        #: The namespace this operation is a method of, or '' for the client itself.
        self.namespace = prefix if prefix in NAMESPACES and rest else ''
        #: The method's name in its namespace.
        self.method_name = rest if self.namespace else self.name
        parameters = spec.get('parameters', [])
        self.in_path = [p for p in parameters if p['in'] == 'path']
        self.in_query = [p for p in parameters if p['in'] == 'query']
        content = spec.get('requestBody', {}).get('content', {})
        self.body: dict[str, Any] | None = content.get('application/json', {}).get('schema')
        self.body_required = bool(spec.get('requestBody', {}).get('required'))
        self.answer, self.answer_kind = self._answer(spec.get('responses', {}))

    @staticmethod
    def _answer(responses: dict[str, Any]) -> tuple[dict[str, Any] | None, str]:
        for status in sorted(code for code in responses if code.startswith('2')):
            content = responses[status].get('content', {})
            if 'application/json' in content and content['application/json'].get('schema'):
                return content['application/json']['schema'], 'json'
            if 'text/html' in content:
                return None, 'text'
        return None, 'none'

    @property
    def summary(self) -> str:
        return self.spec.get('description') or self.spec.get('summary') or ''


def operations(document: dict[str, Any]) -> list[Operation]:
    found = [
        Operation(path, method, spec)
        for path, item in document['paths'].items()
        for method, spec in item.items()
        if spec['operationId'] not in HAND_WRITTEN
    ]
    return sorted(found, key=lambda operation: operation.name)


class PythonTypes:
    """JSON Schema to a Python annotation."""

    def __init__(self) -> None:
        self.typing: set[str] = set()
        self.datetime = False

    def of(self, schema: dict[str, Any]) -> str:
        name = ref_name(schema)
        if name:
            return name
        if 'anyOf' in schema:
            members = list(dict.fromkeys(self.of(member) for member in schema['anyOf']))
            return ' | '.join(members)
        if 'const' in schema:
            self.typing.add('Literal')
            return f'Literal[{schema["const"]!r}]'
        if 'enum' in schema:
            self.typing.add('Literal')
            return f'Literal[{", ".join(repr(value) for value in schema["enum"])}]'
        kind = schema.get('type')
        if kind == 'string':
            if schema.get('format') == 'date-time':
                self.datetime = True
                return 'datetime'
            return 'str'
        if kind in ('integer', 'number', 'boolean', 'null'):
            return {'integer': 'int', 'number': 'float', 'boolean': 'bool', 'null': 'None'}[kind]
        if kind == 'array':
            return f'list[{self.of(schema.get("items", {}))}]'
        if kind == 'object' and isinstance(schema.get('additionalProperties'), dict):
            return f'dict[str, {self.of(schema["additionalProperties"])}]'
        if kind == 'object':
            self.typing.add('Any')
            return 'dict[str, Any]'
        self.typing.add('Any')
        return 'Any'


class TsTypes:
    """JSON Schema to a TypeScript type."""

    def of(self, schema: dict[str, Any]) -> str:
        name = ref_name(schema)
        if name:
            return name
        if 'anyOf' in schema:
            return ' | '.join(dict.fromkeys(self.of(member) for member in schema['anyOf']))
        if 'const' in schema:
            return json.dumps(schema['const'])
        if 'enum' in schema:
            return ' | '.join(json.dumps(value) for value in schema['enum'])
        kind = schema.get('type')
        if kind == 'string':
            return 'string'
        if kind in ('integer', 'number'):
            return 'number'
        if kind == 'boolean':
            return 'boolean'
        if kind == 'null':
            return 'null'
        if kind == 'array':
            item = self.of(schema.get('items', {}))
            return f'Array<{item}>'
        if kind == 'object' and isinstance(schema.get('additionalProperties'), dict):
            return f'Record<string, {self.of(schema["additionalProperties"])}>'
        if kind == 'object':
            return 'Record<string, unknown>'
        return 'unknown'


class PythonClient:
    """`models.py` and `api.py`."""

    def __init__(self, document: dict[str, Any]) -> None:
        self.document = document
        self.schemas: dict[str, Any] = document['components']['schemas']

    def models(self) -> str:
        types = PythonTypes()
        body: list[str] = []
        for name in sorted(self.schemas):
            body += ['', '', *self._model(name, self.schemas[name], types)]
        body += ['', ''] + [f'{name}.model_rebuild()' for name in sorted(self.schemas)]
        head = [
            f'"""Every shape the client API sends or answers, as a Pydantic model.\n\n{BANNER}\n"""',
            '',
            'from __future__ import annotations',
            '',
        ]
        if types.datetime:
            head.append('from datetime import datetime')
        if types.typing:
            head.append(f'from typing import {", ".join(sorted(types.typing))}')
        head += ['', 'from pydantic import BaseModel, ConfigDict, Field']
        return '\n'.join(head + body) + '\n'

    def _model(self, name: str, schema: dict[str, Any], types: PythonTypes) -> list[str]:
        lines = [f'class {name}(BaseModel):']
        lines += docstring(schema.get('description') or schema.get('title') or name, '    ')
        # Fields a newer service adds are kept, not refused.
        lines += ['', "    model_config = ConfigDict(extra='allow', populate_by_name=True)"]
        required = set(schema.get('required', []))
        for prop, spec in schema.get('properties', {}).items():
            annotation = types.of(spec)
            attribute = python_name(prop)
            alias = f'alias={prop!r}' if attribute != prop else ''
            if prop in required:
                value = f' = Field({alias})' if alias else ''
            elif 'default' not in spec and spec.get('type') in ('array', 'object'):
                # The service always answers these; empty when it has nothing.
                factory = 'list' if spec['type'] == 'array' else 'dict'
                value = f' = Field({", ".join(part for part in (f"default_factory={factory}", alias) if part)})'
            else:
                default = spec.get('default')
                if default is None and 'None' not in annotation.split(' | '):
                    annotation += ' | None'
                arguments = ', '.join(part for part in (f'default={default!r}', alias) if part)
                value = f' = Field({arguments})'
            lines.append(f'    {attribute}: {annotation}{value}')
        if not schema.get('properties'):
            lines.append('    pass')
        return lines

    def api(self) -> str:
        types = PythonTypes()
        grouped: dict[str, list[str]] = {name: [] for name in ('', *NAMESPACES)}
        for operation in operations(self.document):
            grouped[operation.namespace] += [''] + self._method(operation, types)
        methods = [line for lines in grouped.values() for line in lines]
        used = sorted(set(re.findall(r'\b([A-Z]\w+)\b', '\n'.join(methods))) & set(self.schemas))
        head = [
            f'"""Every operation of the client API, one async method each.\n\n{BANNER}\n"""',
            '',
            'from __future__ import annotations',
            '',
            'from collections.abc import Awaitable, Callable',
        ]
        if types.datetime:
            head.append('from datetime import datetime')
        typing = sorted(types.typing | {'Any'})
        head += [f'from typing import {", ".join(typing)}', 'from urllib.parse import quote', '']
        if used:
            head += imports('igni_artifacts_client.models', used)
        head += [
            '',
            '',
            'def _segment(value: object) -> str:',
            '    """One path segment, encoded."""',
            "    return quote(str(value), safe='')",
        ]
        for prefix, (name, about) in NAMESPACES.items():
            head += [
                '',
                '',
                f'class {name}:',
                f'    """`{prefix}`: {about}"""',
                '',
                '    def __init__(self, call: Callable[..., Awaitable[Any]]) -> None:',
                '        self._call = call',
                *grouped[prefix],
            ]
        head += [
            '',
            '',
            'class DocChainApi:',
            '    """Every operation of the client API; the client provides `_call`."""',
            '',
            *[f'    {prefix}: {name}' for prefix, (name, _) in NAMESPACES.items()],
            '',
            '    async def _call(',
            '        self,',
            '        method: str,',
            '        path: str,',
            '        *,',
            '        params: dict[str, Any] | None = None,',
            '        body: Any = None,',
            '        answer: Any = None,',
            "        kind: str = 'json',",
            '    ) -> Any:',
            '        raise NotImplementedError',
        ]
        return '\n'.join(head + grouped['']) + '\n'

    def _method(self, operation: Operation, types: PythonTypes) -> list[str]:
        positional = [f'{python_name(p["name"])}: {types.of(p["schema"])}' for p in operation.in_path]
        if operation.body is not None:
            body_type = types.of(operation.body)
            positional.append(f'body: {body_type}' if operation.body_required else f'body: {body_type} | None = None')
        keywords = []
        for parameter in sorted(operation.in_query, key=lambda p: not p.get('required')):
            annotation = types.of(parameter['schema'])
            attribute = python_name(parameter['name'])
            if parameter.get('required'):
                keywords.append(f'{attribute}: {annotation}')
            else:
                default = parameter['schema'].get('default')
                if isinstance(default, (list, dict)):
                    # A list or an object is never a default: left out, the service's own default applies.
                    default = None
                if default is None and 'None' not in annotation.split(' | '):
                    annotation += ' | None'
                keywords.append(f'{attribute}: {annotation} = {default!r}')
        signature = ['self', *positional] + (['*', *keywords] if keywords else [])
        if operation.answer_kind == 'json' and operation.answer is not None:
            returns = types.of(operation.answer)
            answer = returns
        elif operation.answer_kind == 'text':
            returns, answer = 'str', 'None'
        else:
            returns, answer = 'None', 'None'
        path = operation.path
        for parameter in operation.in_path:
            path = path.replace('{' + parameter['name'] + '}', '{_segment(' + python_name(parameter['name']) + ')}')
        spelled = f'f{path!r}' if operation.in_path else repr(path)
        lines = [f'    async def {operation.method_name}({", ".join(signature)}) -> {returns}:']
        if len(lines[0]) > 120:
            # As the formatter lays out a signature that does not fit on one line.
            lines = [
                f'    async def {operation.method_name}(',
                *(f'        {part},' for part in signature),
                f'    ) -> {returns}:',
            ]
        lines += docstring(operation.summary, '        ')
        call = [f"            {operation.method!r},", f"            {spelled},"]
        if operation.in_query:
            pairs = [f'{p["name"]!r}: {python_name(p["name"])}' for p in operation.in_query]
            one_line = f'            params={{{", ".join(pairs)}}},'
            if len(one_line) <= 120:
                call.append(one_line)
            else:
                call += ['            params={', *(f'                {pair},' for pair in pairs), '            },']
        if operation.body is not None:
            call.append('            body=body,')
        call.append(f'            answer={answer},')
        if operation.answer_kind != 'json':
            call.append(f"            kind={operation.answer_kind!r},")
        lines += ['        return await self._call(', *call, '        )']
        return lines


class TypeScriptClient:
    """`models.ts` and `api.ts`."""

    def __init__(self, document: dict[str, Any]) -> None:
        self.document = document
        self.schemas: dict[str, Any] = document['components']['schemas']
        self.types = TsTypes()

    def models(self) -> str:
        lines = [f'/**\n * Every shape the client API sends or answers.\n *\n * {BANNER}\n */']
        for name in sorted(self.schemas):
            schema = self.schemas[name]
            required = set(schema.get('required', []))
            lines += ['', *jsdoc(schema.get('description') or schema.get('title') or name, '')]
            lines.append(f'export interface {name} {{')
            for prop, spec in schema.get('properties', {}).items():
                optional = '' if prop in required else '?'
                key = prop if re.fullmatch(r'[A-Za-z_$][\w$]*', prop) else json.dumps(prop)
                lines.append(f'  {key}{optional}: {self.types.of(spec)};')
            if not schema.get('properties'):
                lines.append('  [key: string]: unknown;')
            lines.append('}')
        return '\n'.join(lines) + '\n'

    def api(self) -> str:
        grouped: dict[str, list[str]] = {name: [] for name in ('', *NAMESPACES)}
        for operation in operations(self.document):
            grouped[operation.namespace] += [''] + self._method(operation)
        methods = [line for lines in grouped.values() for line in lines]
        used = sorted(set(re.findall(r'\b([A-Z]\w+)\b', '\n'.join(methods))) & set(self.schemas))
        head = [f'/**\n * Every operation of the client API, one method each.\n *\n * {BANNER}\n */', '']
        if used:
            head += ['import type {', *[f'  {name},' for name in used], '} from "./models.js";', '']
        head += [
            '/** How the client sends one call; the transport it is built with provides it. */',
            'export type Call = <T>(',
            '  method: string,',
            '  path: string,',
            '  options: { query?: Record<string, unknown>; body?: unknown; kind?: "json" | "text" | "none" },',
            ') => Promise<T>;',
        ]
        for prefix, (name, about) in NAMESPACES.items():
            head += [
                '',
                f'/** `{prefix}`: {about} */',
                f'export class {name} {{',
                '  constructor(protected readonly call: Call) {}',
                *grouped[prefix],
                '}',
            ]
        head += [
            '',
            '/** Every operation of the client API. */',
            'export class DocChainApi {',
            *[f'  readonly {prefix}: {name};' for prefix, (name, _) in NAMESPACES.items()],
            '',
            '  constructor(protected readonly call: Call) {',
            *[f'    this.{prefix} = new {name}(call);' for prefix, (name, _) in NAMESPACES.items()],
            '  }',
        ]
        return '\n'.join(head + grouped[''] + ['}']) + '\n'

    def _method(self, operation: Operation) -> list[str]:
        parameters = [f'{camel(p["name"])}: {self.types.of(p["schema"])}' for p in operation.in_path]
        if operation.body is not None:
            body_type = self.types.of(operation.body)
            parameters.append(f'body: {body_type}' if operation.body_required else f'body?: {body_type}')
        if operation.in_query:
            fields = '; '.join(
                f'{p["name"]}{"" if p.get("required") else "?"}: {self.types.of(p["schema"])}'
                for p in operation.in_query
            )
            optional = '' if any(p.get('required') for p in operation.in_query) else ' = {}'
            parameters.append(f'query: {{ {fields} }}{optional}')
        if operation.answer_kind == 'json' and operation.answer is not None:
            returns = self.types.of(operation.answer)
        elif operation.answer_kind == 'text':
            returns = 'string'
        else:
            returns = 'void'
        path = operation.path
        for parameter in operation.in_path:
            path = path.replace(
                '{' + parameter['name'] + '}', '${encodeURIComponent(String(' + camel(parameter['name']) + '))}'
            )
        options = []
        if operation.in_query:
            options.append('query')
        if operation.body is not None:
            options.append('body')
        if operation.answer_kind != 'json':
            options.append(f'kind: "{operation.answer_kind}"')
        signature = f'  {camel(operation.method_name)}({", ".join(parameters)}): Promise<{returns}> {{'
        lines = [*jsdoc(operation.summary, '  '), signature]
        spelled = f'{{ {", ".join(options)} }}' if options else '{}'
        lines.append(f'    return this.call<{returns}>("{operation.method}", `{path}`, {spelled});')
        lines.append('  }')
        return lines


def identifiers(document: dict[str, Any]) -> dict[str, Any]:
    """Every schema named as both languages can name it, and every reference to it renamed to match.

    FastAPI names a model twice when what it reads and what it writes differ (`TypeDefinition-Input`,
    `TypeDefinition-Output`): neither is an identifier. Each becomes `TypeDefinitionInput`, `TypeDefinitionOutput`.
    """
    schemas = document['components']['schemas']
    renamed = {name: re.sub(r'[^A-Za-z0-9_]', '', name) for name in schemas}
    if len(set(renamed.values())) != len(renamed):
        raise SystemExit('two schemas name the same identifier once made one')

    def walk(node: Any) -> Any:
        if isinstance(node, dict):
            return {
                key: (_REF + renamed[value.removeprefix(_REF)])
                if key == '$ref' and isinstance(value, str) and value.removeprefix(_REF) in renamed
                else walk(value)
                for key, value in node.items()
            }
        if isinstance(node, list):
            return [walk(each) for each in node]
        return node

    walked = walk(document)
    walked['components']['schemas'] = {renamed[name]: walk(schema) for name, schema in schemas.items()}
    return walked


def outputs() -> dict[Path, str]:
    document = identifiers(json.loads(DOCUMENT.read_text()))
    python = PythonClient(document)
    typescript = TypeScriptClient(document)
    makers: dict[Path, Callable[[], str]] = {
        PYTHON / 'models.py': python.models,
        PYTHON / 'api.py': python.api,
        TYPESCRIPT / 'models.ts': typescript.models,
        TYPESCRIPT / 'api.ts': typescript.api,
    }
    return {path: make() for path, make in makers.items()}


def main() -> int:
    stale = [path for path, text in outputs().items() if not path.exists() or path.read_text() != text]
    if '--check' in sys.argv[1:]:
        for path in stale:
            print(f'{path.relative_to(ROOT)} is stale: run python tools/codegen.py', file=sys.stderr)
        return 1 if stale else 0
    for path, text in outputs().items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        print(f'wrote {path.relative_to(ROOT)}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
