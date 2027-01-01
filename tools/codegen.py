"""Generate the open clients' models and calls from the client API's description, `openapi.json`.

    python tools/codegen.py          # write them
    python tools/codegen.py --check  # exit 1 when any is stale

Python (`python/src/doc_chain/{models,api}.py`): a
Pydantic model per schema, and a `DocChainApi` with one async method per
operation. TypeScript (`typescript/src/{models,api}.ts`): an
interface per schema, and a `DocChainApi` with one method per operation.
An operation named `chain_*`, `graph_*`, `sql_*`, `watches_*` or `files_*` is a method of `DocChainApi.chain`,
`.graph`, `.sql`, `.watches` or `.files`, named by the rest (`chain_verify` is `doc_chain.chain.verify`).
An answer that streams (`application/x-ndjson`) is a `Lines`: its rows as they come, or `all()` of them; an
operation that answers JSON too has both, the streamed one named `<name>_stream`.
Both call one transport method the hand-written client provides. The
comment stream, the document room and a file's bytes are hand-written beside them.
"""

from __future__ import annotations

from collections.abc import Callable
import copy
import json
import keyword
from pathlib import Path
import re
import sys
import textwrap
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DOCUMENT = ROOT / 'openapi.json'
PYTHON = ROOT / 'python' / 'src' / 'doc_chain'
TYPESCRIPT = ROOT / 'typescript' / 'src'
BANNER = 'GENERATED from openapi.json by tools/codegen.py; do not edit.'
#: Operations whose answer is not one JSON value: hand-written in each client.
HAND_WRITTEN = frozenset({'stream_comments', 'watches_stream', 'files_send', 'files_open'})
_REF = '#/components/schemas/'
#: Fields of a request that name somebody: each also takes a group, a person or an app (`refs.subject_of`).
SUBJECTS = frozenset({'who', 'notify', 'by', 'member', 'audience', 'readers', 'writers'})
#: Fields of a request that name a document by its slug: each also takes the document (`refs.slug_of`).
SLUGS = frozenset({'slug', 'slugs', 'target'})
#: Ids a caller makes up or holds itself, never another thing's: sent as given.
OWN_IDS = frozenset({'doc_id', 'session_id', 'machine_id'})


def reference(name: str, model: str = '') -> str | None:
    """What a request's field or parameter takes besides a string: `Ref`, `Slug`, `Subject`, or None."""
    if name in SUBJECTS:
        return 'Subject'
    if name in SLUGS:
        return 'Slug'
    if name in OWN_IDS:
        return None
    if name.endswith(('_id', '_ids')) or (name == 'id' and model == 'Approver'):
        return 'Ref'
    return None


def requested(document: dict[str, Any]) -> set[str]:
    """The schemas a request sends, however deep: only these take things for their ids."""
    schemas = document['components']['schemas']
    found: set[str] = set()

    def walk(node: Any) -> None:
        if isinstance(node, dict):
            name = ref_name(node)
            if name and name not in found:
                found.add(name)
                walk(schemas[name])
            for value in node.values():
                walk(value)
        elif isinstance(node, list):
            for value in node:
                walk(value)

    for methods in document['paths'].values():
        for spec in methods.values():
            walk(spec.get('requestBody', {}))
    return found
#: Operation-name prefixes that are namespaces of the client, and what each holds.
NAMESPACES = {
    'chain': ('ChainApi', "A document's chain: its versions, sources, holds, drafts and staleness."),
    'graph': ('GraphApi', 'The documents graph: Cypher, search, relations and paths.'),
    'sql': ('SqlApi', "Raw read-only SQL over the organisation's tables, as only what the caller may read."),
    'watches': ('WatchesApi', 'Watches: conditions over documents, and the events that tell whom they name.'),
    'files': ('FilesApi', "A document's files, and the organisation's own store they are kept in."),
    'bi': ('BiApi', "The BI export: how current it is, and what it holds (an admin's)."),
    'storage': ('StorageApi', "An organisation's graph and its replicas (an igni super admin's)."),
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
        self.timed = False
        #: Whether its answer can come as it streams, one JSON line at a time.
        self.streams = any(
            'application/x-ndjson' in answer.get('content', {})
            for status, answer in spec.get('responses', {}).items()
            if status.startswith('2')
        )
        if self.streams and self.answer_kind == 'none':
            self.answer_kind = 'lines'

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
    for operation in [each for each in found if each.streams and each.answer_kind == 'json']:
        streamed = copy.copy(operation)
        streamed.method_name, streamed.answer_kind = f'{operation.method_name}_stream', 'lines'
        found.append(streamed)
    schemas = document['components']['schemas']
    for operation in found:
        sent = schemas.get(ref_name(operation.body or {}) or '', {})
        #: A read the service stops at its `timeout`: the client sends its own default when the call gives none.
        operation.timed = 'timeout' in sent.get('properties', {})
    return sorted(found, key=lambda operation: operation.name)


def is_enum(schema: dict[str, Any]) -> bool:
    """Whether a named schema is a set of string values rather than an object."""
    return 'enum' in schema and schema.get('type') == 'string'


def member_name(value: str) -> str:
    """An enum member's name for a value: `not_required` is `NOT_REQUIRED`."""
    name = re.sub(r'[^0-9A-Za-z]+', '_', value).strip('_').upper() or 'EMPTY'
    return f'_{name}' if name[0].isdigit() else name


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
        self.requested = requested(document)
        self.references: set[str] = set()

    def models(self) -> str:
        types = PythonTypes()
        body: list[str] = []
        # Enums first: a model's default may name one of their members.
        for name in sorted(self.schemas, key=lambda n: (not is_enum(self.schemas[n]), n)):
            body += ['', '', *self._model(name, self.schemas[name], types)]
        body += ['', ''] + [f'{name}.model_rebuild()' for name in sorted(self.schemas) if not is_enum(self.schemas[name])]
        head = [
            f'"""Every shape the client API sends or answers, as a Pydantic model.\n\n{BANNER}\n"""',
            '',
            'from __future__ import annotations',
            '',
        ]
        if types.datetime:
            head.append('from datetime import datetime')
        if getattr(self, 'enums', False):
            head.append('from enum import StrEnum')
        if types.typing:
            head.append(f'from typing import {", ".join(sorted(types.typing))}')
        head += ['', 'from pydantic import BaseModel, ConfigDict, Field']
        if self.references:
            head += ['', f'from doc_chain.refs import {", ".join(sorted(self.references))}']
        return '\n'.join(head + body) + '\n'

    def _model(self, name: str, schema: dict[str, Any], types: PythonTypes) -> list[str]:
        if is_enum(schema):
            # A set of values the service names: an enum, whose members are the strings themselves.
            self.enums = True
            lines = [f'class {name}(StrEnum):']
            lines += docstring(schema.get('description') or schema.get('title') or name, '    ')
            lines += [''] + [f'    {member_name(value)} = {value!r}' for value in schema['enum']]
            return lines
        lines = [f'class {name}(BaseModel):']
        lines += docstring(schema.get('description') or schema.get('title') or name, '    ')
        # Fields a newer service adds are kept, not refused.
        lines += ['', "    model_config = ConfigDict(extra='allow', populate_by_name=True)"]
        required = set(schema.get('required', []))
        for prop, spec in schema.get('properties', {}).items():
            annotation = types.of(spec)
            kind = reference(prop, name) if name in self.requested else None
            if kind and re.search(r'\bstr\b', annotation):
                # Takes the thing as well as its id: a group, a type, a project, a document.
                annotation = re.sub(r'\bstr\b', kind, annotation)
                self.references.add(kind)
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
                named = ref_name(spec) or next((ref_name(m) for m in spec.get('anyOf', []) if ref_name(m)), None)
                given = repr(default)
                if named and is_enum(self.schemas.get(named, {})) and isinstance(default, str):
                    given = f'{named}.{member_name(default)}'
                arguments = ', '.join(part for part in (f'default={given}', alias) if part)
                value = f' = Field({arguments})'
            line = f'    {attribute}: {annotation}{value}'
            if len(line) > 120 and annotation.startswith('Literal[') and annotation.endswith(']'):
                # A long choice of values, one a line, as the formatter would.
                values = annotation[len('Literal[') : -1].split(', ')
                line = '\n'.join(
                    [f'    {attribute}: Literal[', *(f'        {v},' for v in values), f'    ]{value}']
                )
            lines.append(line)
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
            'from collections.abc import Callable',
        ]
        if types.datetime:
            head.append('from datetime import datetime')
        typing = sorted(types.typing | {'Any'})
        head += [f'from typing import {", ".join(typing)}', 'from urllib.parse import quote', '']
        if re.search(r'-> Lines:', '\n'.join(methods)):
            head.append('from doc_chain.lines import Lines')
        if used:
            head += imports('doc_chain.models', used)
        helpers = sorted(
            name
            for name in ('Ref', 'Slug', 'Subject', 'id_of', 'slug_of', 'subject_of')
            if re.search(rf'\b{name}\b', '\n'.join(methods))
        )
        if helpers:
            head.append(f'from doc_chain.refs import {", ".join(helpers)}')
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
                '    def __init__(self, call: Callable[..., Any]) -> None:',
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
            '    def _call(',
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

    def _annotation(self, parameter: dict[str, Any], types: PythonTypes) -> str:
        annotation = types.of(parameter['schema'])
        kind = reference(parameter['name'])
        if kind and re.search(r'\bstr\b', annotation):
            self.references.add(kind)
            return re.sub(r'\bstr\b', kind, annotation)
        return annotation

    @staticmethod
    def _sent(parameter: dict[str, Any], quote: str = "'") -> str:
        """The expression that sends a parameter: its id, slug or subject when it may be the thing itself.

        `quote` is `"` inside an f-string, whose own quotes are `'`.
        """
        attribute = python_name(parameter['name'])
        kind = reference(parameter['name'])
        if kind == 'Ref':
            return f'id_of({attribute}, {quote}{parameter["name"]}{quote})'
        if kind == 'Slug':
            return f'slug_of({attribute})'
        if kind == 'Subject':
            return f'subject_of({attribute})'
        return attribute

    def _method(self, operation: Operation, types: PythonTypes) -> list[str]:
        positional = [f'{python_name(p["name"])}: {self._annotation(p, types)}' for p in operation.in_path]
        if operation.body is not None:
            body_type = types.of(operation.body)
            positional.append(f'body: {body_type}' if operation.body_required else f'body: {body_type} | None = None')
        keywords = []
        for parameter in sorted(operation.in_query, key=lambda p: not p.get('required')):
            annotation = self._annotation(parameter, types)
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
        elif operation.answer_kind == 'lines':
            returns, answer = 'Lines', 'None'
        else:
            returns, answer = 'None', 'None'
        streamed = operation.answer_kind == 'lines'
        define = 'def' if streamed else 'async def'
        path = operation.path
        for parameter in operation.in_path:
            path = path.replace('{' + parameter['name'] + '}', '{_segment(' + self._sent(parameter, '"') + ')}')
        spelled = f'f{path!r}' if operation.in_path else repr(path)
        lines = [f'    {define} {operation.method_name}({", ".join(signature)}) -> {returns}:']
        if len(lines[0]) > 120:
            # As the formatter lays out a signature that does not fit on one line.
            lines = [
                f'    {define} {operation.method_name}(',
                *(f'        {part},' for part in signature),
                f'    ) -> {returns}:',
            ]
        lines += docstring(operation.summary, '        ')
        call = [f"            {operation.method!r},", f"            {spelled},"]
        if len(call[1]) > 120:
            # Two f-strings side by side, split at a slash, as the formatter would leave them.
            cut = path.rindex('/', 0, path.index('}') + 1 + (len(path) - path.index('}') - 1) // 2)
            call[1:2] = [
                '            (',
                f'                f{path[:cut]!r}',
                f'                f{path[cut:]!r}',
                '            ),',
            ]
        if operation.in_query:
            pairs = [f'{p["name"]!r}: {self._sent(p)}' for p in operation.in_query]
            one_line = f'            params={{{", ".join(pairs)}}},'
            if len(one_line) <= 120:
                call.append(one_line)
            else:
                call += ['            params={', *(f'                {pair},' for pair in pairs), '            },']
        if operation.body is not None:
            call.append('            body=body,')
        if not streamed:
            call.append(f'            answer={answer},')
        if operation.answer_kind != 'json':
            call.append(f"            kind={operation.answer_kind!r},")
        lines += [f'        return {"" if streamed else "await "}self._call(', *call, '        )']
        return lines


class TypeScriptClient:
    """`models.ts` and `api.ts`."""

    def __init__(self, document: dict[str, Any]) -> None:
        self.document = document
        self.schemas: dict[str, Any] = document['components']['schemas']
        self.types = TsTypes()
        self.requested = requested(document)
        self.shapes = self._shapes()
        #: What each operation's query names, keyed `?<method>`; filled as the methods are written.
        self.queries: dict[str, dict[str, str]] = {}

    def _shapes(self) -> dict[str, dict[str, str]]:
        """Each request shape that names things, however deep: its fields that do, and how (`refs.resolve`)."""
        shapes: dict[str, dict[str, str]] = {}
        changed = True
        while changed:
            changed = False
            for name in sorted(self.requested):
                fields = {}
                for prop, spec in self.schemas[name].get('properties', {}).items():
                    kind = reference(prop, name)
                    if kind and 'string' in json.dumps(spec):
                        fields[prop] = json.dumps({'Ref': 'ref', 'Slug': 'slug', 'Subject': 'subject'}[kind])
                        continue
                    nested = [n for n in re.findall(r'"#/components/schemas/(\w+)"', json.dumps(spec)) if n in shapes]
                    if nested:
                        fields[prop] = f'{{ shape: {json.dumps(nested[0])} }}'
                if fields and shapes.get(name) != fields:
                    shapes[name] = fields
                    changed = True
        return shapes

    def models(self) -> str:
        lines = [f'/**\n * Every shape the client API sends or answers.\n *\n * {BANNER}\n */']
        lines += ['', 'import type { Ref, Slug, Subject } from "./refs.js";']
        for name in sorted(self.schemas):
            schema = self.schemas[name]
            required = set(schema.get('required', []))
            lines += ['', *jsdoc(schema.get('description') or schema.get('title') or name, '')]
            if is_enum(schema):
                # A set of values the service names: its members by name, and the type of any one of them.
                lines.append(f'export const {name} = {{')
                lines += [f'  {member_name(value)}: {json.dumps(value)},' for value in schema['enum']]
                lines += ['} as const;', f'export type {name} = (typeof {name})[keyof typeof {name}];']
                continue
            lines.append(f'export interface {name} {{')
            for prop, spec in schema.get('properties', {}).items():
                optional = '' if prop in required else '?'
                key = prop if re.fullmatch(r'[A-Za-z_$][\w$]*', prop) else json.dumps(prop)
                annotation = self.types.of(spec)
                kind = reference(prop, name) if name in self.requested else None
                if kind:
                    # Takes the thing as well as its id: a group, a type, a project, a document.
                    annotation = re.sub(r'\bstring\b', kind, annotation)
                lines.append(f'  {key}{optional}: {annotation};')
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
            head += ['import type {', *[f'  {name},' for name in used], '} from "./models.js";']
        text = '\n'.join(methods)
        helpers = [n for n in ('idOf', 'resolve', 'slugOf', 'subjectOf') if re.search(rf'\b{n}\(', text)]
        kinds = [n for n in ('Ref', 'Slug', 'Subject') if re.search(rf'\b{n}\b', text)]
        if helpers:
            head.append(f'import {{ {", ".join(helpers)} }} from "./refs.js";')
        if re.search(r'\bas unknown as Lines\b', text):
            head.append('import type { Lines } from "./lines.js";')
        if kinds or 'SHAPES' in text:
            head.append(f'import type {{ {", ".join([*kinds, "Shape"])} }} from "./refs.js";')
        head.append('')
        if 'SHAPES' in text:
            head += ['/** The request shapes whose fields may name things, and how (`refs.resolve`). */']
            head.append('const SHAPES: Record<string, Shape> = {')
            for shape, fields in sorted({**self.shapes, **self.queries}.items()):
                head.append(f'  {json.dumps(shape)}: {{ {", ".join(f"{k}: {v}" for k, v in fields.items())} }},')
            head += ['};', '']
        head += [
            '/** How the client sends one call; the transport it is built with provides it. */',
            'export type Call = <T>(',
            '  method: string,',
            '  path: string,',
            '  options: { query?: Record<string, unknown>; body?: unknown; kind?: "json" | "text" | "none" | "lines"; timed?: boolean },',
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

    def _typed(self, parameter: dict[str, Any]) -> str:
        annotation = self.types.of(parameter['schema'])
        kind = reference(parameter['name'])
        return re.sub(r'\bstring\b', kind, annotation) if kind else annotation

    def _method(self, operation: Operation) -> list[str]:
        parameters = [f'{camel(p["name"])}: {self._typed(p)}' for p in operation.in_path]
        if operation.body is not None:
            body_type = self.types.of(operation.body)
            parameters.append(f'body: {body_type}' if operation.body_required else f'body?: {body_type}')
        if operation.in_query:
            fields = '; '.join(
                f'{p["name"]}{"" if p.get("required") else "?"}: {self._typed(p)}' for p in operation.in_query
            )
            optional = '' if any(p.get('required') for p in operation.in_query) else ' = {}'
            parameters.append(f'query: {{ {fields} }}{optional}')
        if operation.answer_kind == 'json' and operation.answer is not None:
            returns = self.types.of(operation.answer)
        elif operation.answer_kind == 'text':
            returns = 'string'
        elif operation.answer_kind == 'lines':
            returns = 'Lines'
        else:
            returns = 'void'
        path = operation.path
        for parameter in operation.in_path:
            sent = camel(parameter['name'])
            kind = reference(parameter['name'])
            if kind == 'Ref':
                sent = f'idOf({sent}, "{parameter["name"]}")'
            elif kind == 'Slug':
                sent = f'slugOf({sent})'
            elif kind == 'Subject':
                sent = f'subjectOf({sent})'
            path = path.replace('{' + parameter['name'] + '}', '${encodeURIComponent(String(' + sent + '))}')
        options = []
        if operation.in_query:
            named = {p['name']: reference(p['name']) for p in operation.in_query if reference(p['name'])}
            if named:
                key = f'?{operation.method_name}'
                self.queries[key] = {k: json.dumps(v.lower()) for k, v in named.items()}
                options.append(f'query: resolve(SHAPES, {json.dumps(key)}, query) as Record<string, unknown>')
            else:
                options.append('query')
        if operation.body is not None:
            body_shape = ref_name(operation.body)
            if body_shape in self.shapes:
                options.append(f'body: resolve(SHAPES, {json.dumps(body_shape)}, body)')
            else:
                options.append('body')
        if operation.answer_kind != 'json':
            options.append(f'kind: "{operation.answer_kind}"')
        if operation.timed:
            options.append('timed: true')
        streamed = operation.answer_kind == 'lines'
        promised = returns if streamed else f'Promise<{returns}>'
        signature = f'  {camel(operation.method_name)}({", ".join(parameters)}): {promised} {{'
        lines = [*jsdoc(operation.summary, '  '), signature]
        spelled = f'{{ {", ".join(options)} }}' if options else '{}'
        if streamed:
            # The transport answers a streamed call at once with its `Lines`, which open when read.
            lines.append(f'    return this.call<never>("{operation.method}", `{path}`, {spelled}) as unknown as Lines;')
        else:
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
