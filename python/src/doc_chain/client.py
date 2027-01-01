"""DocChain, from your own code: every call of the client API, as a person, an app or one of its spaces.

    doc_chain = DocChain.as_app(app, 'https://docchain.example.com')
    found = await doc_chain.graph.search(q='rollback', project_id=project)
    rows = await doc_chain.graph.cypher(
        GraphCypherQuery(cypher='MATCH (d:Document {name: $name}) RETURN d', parameters={'name': 'Runbook'})
    )
    async for row in doc_chain.sql.query(SqlQuery(sql='SELECT title FROM bi.documents')):
        ...

A read you write yourself (Cypher, SQL, a saved query) runs for 10 seconds at most unless you say otherwise: for the
client, `DocChain.as_app(app, url, timeout=60)`, or for one read, `GraphCypherQuery(..., timeout=60)`;
`timeout=None` there runs it for as long as it takes. The service stops a read at its timeout and says so.

Writes are strong unless asked otherwise: in the graph before their answer. A bulk load can be eventual, and the
client's reads still see its own writes (they wait for the newest change it was given):

    bulk = doc_chain.with_consistency('eventual')
    for page in pages:
        await bulk.chain.start(page)
    found = await doc_chain.project_documents(project)   # waits until the load is in the graph

The calls are generated from the service's own description
(`doc_chain.api`). This adds where the token comes from, the
one retry after a refused token, the errors, consistency, the comment
stream and the document room.
"""

from __future__ import annotations

import asyncio
import json
from collections.abc import AsyncIterator, Awaitable, Callable
from contextlib import asynccontextmanager
from typing import Any

import httpx
from pydantic import BaseModel, TypeAdapter

from doc_chain.api import BiApi, ChainApi, DocChainApi, GraphApi, SqlApi, WatchesApi
from doc_chain.consistency import AFTER, ASK, SEQ, Changes, Consistency
from doc_chain.errors import ServiceUnavailable, error_for
from doc_chain.files import Files
from doc_chain.lines import Lines
from doc_chain.models import WatchEventsView
from doc_chain.room import DocumentRoom
from doc_chain.tokens.exchanged import Exchanged, ExchangesTokens
from doc_chain.tokens.inside_igni import InsideIgni
from doc_chain.tokens.source import TokenSource
from doc_chain.tokens.supplied import Supplied

#: How many times a read waiting for the graph comes back before it gives up.
CATCH_UP_TRIES = 3
#: Whom an app says it acts for (`DocChain.acting_for`).
ACTING_FOR = 'X-DocChain-Acting-For'
#: Seconds a read you write yourself may run when neither it nor the client says.
TIMEOUT = 10.0
#: Seconds the client waits past a read's timeout: the service's own answer that it stopped comes first.
TIMEOUT_MARGIN = 5.0
#: Seconds any other call may take.
HTTP_TIMEOUT = 30.0
#: How an answer that streams is asked for.
NDJSON = 'application/x-ndjson'


class DocChain(DocChainApi):
    """One caller's way into one DocChain service."""

    def __init__(
        self,
        url: str | None,
        tokens: TokenSource,
        *,
        http: httpx.AsyncClient | None = None,
        timeout: float | None = TIMEOUT,
        consistency: Consistency = 'strong',
        reads_wait: bool = True,
        _changes: Changes | None = None,
        _acting_for: str = '',
    ) -> None:
        """`timeout`: seconds a read you write yourself may run when it does not say (None: as long as it takes).
        `consistency`: how its writes reach the graph. `reads_wait`: whether its reads wait for its own eventual
        writes (on by default)."""
        if consistency not in ('strong', 'eventual'):
            raise ValueError(f"consistency is 'strong' or 'eventual', not {consistency!r}")
        self._url = url.rstrip('/') if url else None
        self._tokens = tokens
        self._http = http or httpx.AsyncClient(timeout=HTTP_TIMEOUT)
        self._owns_http = http is None
        self.timeout = timeout
        self._adapters: dict[Any, TypeAdapter[Any]] = {}
        self.consistency: Consistency = consistency
        self._reads_wait = reads_wait
        self._changes = _changes or Changes()
        self._acting_for = _acting_for
        self.chain = ChainApi(self._call)
        self.graph = GraphApi(self._call)
        self.sql = SqlApi(self._call)
        self.watches = WatchesApi(self._call)
        self.bi = BiApi(self._call)
        self.files: Files = Files(self._call, self._send, self._http)

    @classmethod
    def as_app(cls, app: ExchangesTokens, url: str, **options: Any) -> DocChain:
        """As an app acting as itself: igni-client's `App`."""
        return cls(url, Exchanged(app, url), **options)

    @classmethod
    def as_space(cls, space: ExchangesTokens, url: str, **options: Any) -> DocChain:
        """As one of an app's spaces, which DocChain treats as its app: igni-client's `Space`."""
        return cls(url, Exchanged(space, url), **options)

    @classmethod
    def as_person(cls, person: ExchangesTokens, url: str, **options: Any) -> DocChain:
        """As a person: igni-client's `Person` (a session) or `ApiKey`."""
        return cls(url, Exchanged(person, url), **options)

    @classmethod
    def inside_igni(cls, url: str | None = None, **options: Any) -> DocChain:
        """With the token igni gives an extension or a VM; the URL is the one igni names, unless given."""
        return cls(url, InsideIgni(), **options)

    @classmethod
    def with_token(cls, url: str, supply: Callable[[], str | Awaitable[str]], **options: Any) -> DocChain:
        """With a token from `supply`, called before each call."""
        return cls(url, Supplied(supply), **options)

    def with_consistency(self, consistency: Consistency) -> DocChain:
        """This client, its writes `consistency`: the same connection, token and the changes it has been given."""
        view = DocChain(
            self._url,
            self._tokens,
            http=self._http,
            timeout=self.timeout,
            consistency=consistency,
            reads_wait=self._reads_wait,
            _changes=self._changes,
            _acting_for=self._acting_for,
        )
        view._url = self._url
        return view

    def acting_for(self, person: str) -> DocChain:
        """This app's client acting for `person` (a user id, or its own id for its end user): DocChain records them
        beside the app, in the hash, on each version and decision it writes. It changes nothing the app may do."""
        view = DocChain(
            self._url,
            self._tokens,
            http=self._http,
            timeout=self.timeout,
            consistency=self.consistency,
            reads_wait=self._reads_wait,
            _changes=self._changes,
            _acting_for=person,
        )
        view._url = self._url
        return view

    @property
    def last_change(self) -> int:
        """The newest change an eventual write of this client was given (0: none); its reads wait for it."""
        return self._changes.newest

    async def __aenter__(self) -> DocChain:
        return self

    async def __aexit__(self, *_: object) -> None:
        await self.aclose()

    async def aclose(self) -> None:
        if self._owns_http:
            await self._http.aclose()

    async def base_url(self) -> str:
        """The service's URL."""
        if self._url is None:
            if not isinstance(self._tokens, InsideIgni):
                raise ValueError('the client needs the service URL')
            self._url = (await self._tokens.service_url()).rstrip('/')
        return self._url

    def _call(
        self,
        method: str,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        body: Any = None,
        answer: Any = None,
        kind: str = 'json',
    ) -> Any:
        """The call's answer, to await; an answer that streams is its `Lines` at once, asked for when read."""
        if kind == 'lines':
            return Lines(lambda: self._streamed(method, path, body))
        return self._answered(method, path, params=params, body=body, answer=answer, kind=kind)

    async def _answered(
        self,
        method: str,
        path: str,
        *,
        params: dict[str, Any] | None,
        body: Any,
        answer: Any,
        kind: str,
    ) -> Any:
        query = {name: value for name, value in (params or {}).items() if value is not None}
        body, wait = self._limited(body)
        response = await self._send(method, path, params=query, json=_payload(body), **wait)
        if kind == 'none' or response.status_code == 204:
            return None
        if kind == 'text':
            return response.text
        if answer is None:
            return response.json()
        return self._adapter(answer).validate_python(response.json())

    def _limited(self, body: Any) -> tuple[Any, dict[str, Any]]:
        """`body` with this client's timeout when it is a read that says none, and how long to wait for its answer:
        a little past the read's timeout, or as long as it takes."""
        if not isinstance(body, BaseModel) or 'timeout' not in type(body).model_fields:
            return body, {}
        if 'timeout' not in body.model_fields_set:
            body = body.model_copy(update={'timeout': self.timeout})
        limit = body.model_dump(include={'timeout'})['timeout']
        return body, {'timeout': None if limit is None else limit + TIMEOUT_MARGIN}

    @asynccontextmanager
    async def _streamed(self, method: str, path: str, body: Any) -> AsyncIterator[httpx.Response]:
        """The answer of a call that streams, open: asked again once with a fresh token, and while the graph says it
        is busy, as `_send` does; refused before its first line, the refusal is raised."""
        body, wait = self._limited(body)
        url = f'{await self.base_url()}{path}'
        extra = {**self._consistency_headers(method), 'Accept': NDJSON}
        fresh, tries = False, 0
        while True:
            headers = {**await self._headers(fresh), **extra}
            try:
                async with self._http.stream(method, url, headers=headers, json=_payload(body), **wait) as response:
                    if response.status_code == 401 and not fresh:
                        fresh = True
                        continue
                    if response.status_code == 429 and tries < CATCH_UP_TRIES:
                        tries += 1
                        await asyncio.sleep(_retry_after(response))
                        continue
                    if response.status_code >= 400:
                        await response.aread()
                        raise error_for(response.status_code, _detail(response), _retry_after(response))
                    self._changes.saw(response.headers.get(SEQ))
                    yield response
                    return
            except httpx.TimeoutException as exc:
                raise _no_answer(wait) from exc

    async def comment_events(self, *, since: str = '') -> AsyncIterator[str]:
        """Each cursor the comment stream announces; answer it with `sync_comments(since=cursor)`.

        Ends when the service closes the stream; reconnect with the last cursor.
        """
        headers = {'Last-Event-ID': since} if since else {}
        for fresh in (False, True):
            token = await self._tokens.token(fresh=fresh)
            async with self._http.stream(
                'GET',
                f'{await self.base_url()}/v1/docchain/comments/stream',
                headers={**headers, 'Authorization': f'Bearer {token}', 'Accept': 'text/event-stream'},
                timeout=None,
            ) as response:
                if response.status_code == 401 and not fresh:
                    continue
                if response.status_code >= 400:
                    await response.aread()
                    raise error_for(response.status_code, _detail(response))
                async for line in response.aiter_lines():
                    if line.startswith('data:'):
                        yield str(json.loads(line.removeprefix('data:').strip()).get('cursor', ''))
                return

    async def follow_watches(self, *, after: int = 0) -> AsyncIterator[WatchEventsView]:
        """Each batch of events that tells you, as they come: whatever is waiting first, then again each time the
        watch stream says there may be more. Save each batch's `next`, and start from it after a restart. Runs until
        cancelled; a closed stream is reconnected, and loses nothing, since the cursor decides what you read."""
        cursor = after
        while True:
            async for _ in self._watch_nudges():
                while True:
                    batch = await self.watches.events(after=cursor)
                    moved, cursor = batch.next != cursor, batch.next
                    if batch.events:
                        yield batch
                    if not moved:
                        break

    async def _watch_nudges(self) -> AsyncIterator[None]:
        """Once on connecting, then once each time the stream says to pull; ends when the service closes it."""
        for fresh in (False, True):
            token = await self._tokens.token(fresh=fresh)
            async with self._http.stream(
                'GET',
                f'{await self.base_url()}/v1/docchain/watches/stream',
                headers={'Authorization': f'Bearer {token}', 'Accept': 'text/event-stream'},
                timeout=None,
            ) as response:
                if response.status_code == 401 and not fresh:
                    continue
                if response.status_code >= 400:
                    await response.aread()
                    raise error_for(response.status_code, _detail(response))
                async for line in response.aiter_lines():
                    if line.strip() == 'event: sync':
                        yield None
                return

    async def room(self, slug: str) -> DocumentRoom:
        """The document's room, joined: who is in it, and its live edits. Needs the `room` extra."""
        base = await self.base_url()
        socket = base.replace('https://', 'wss://', 1).replace('http://', 'ws://', 1)
        return await DocumentRoom.join(f'{socket}/v1/docchain/shared/{slug}/room', await self._tokens.token())

    async def _send(self, method: str, path: str, **arguments: Any) -> httpx.Response:
        try:
            return await self._sent(method, path, **arguments)
        except httpx.TimeoutException as exc:
            raise _no_answer(arguments) from exc

    async def _sent(
        self, method: str, path: str, *, headers: dict[str, str] | None = None, **arguments: Any
    ) -> httpx.Response:
        url = f'{await self.base_url()}{path}'
        extra = {**self._consistency_headers(method), **(headers or {})}
        response = await self._http.request(method, url, headers={**await self._headers(False), **extra}, **arguments)
        if response.status_code == 401:
            response = await self._http.request(
                method, url, headers={**await self._headers(True), **extra}, **arguments
            )
        # Told to come back — a read waiting for the graph, or a graph busy with queries over everything — it does,
        # a few times, as long as it is told.
        for _ in range(CATCH_UP_TRIES):
            if not (response.status_code == 429 or (response.status_code == 503 and AFTER in extra)):
                break
            await asyncio.sleep(_retry_after(response))
            response = await self._http.request(
                method, url, headers={**await self._headers(False), **extra}, **arguments
            )
        if response.status_code >= 400:
            raise error_for(response.status_code, _detail(response), _retry_after(response))
        self._changes.saw(response.headers.get(SEQ))
        return response

    def _consistency_headers(self, method: str) -> dict[str, str]:
        acting = {ACTING_FOR: self._acting_for} if self._acting_for else {}
        if method.upper() in ('GET', 'HEAD'):
            return {AFTER: str(self._changes.newest), **acting} if self._reads_wait and self._changes.newest else acting
        return {ASK: 'eventual', **acting} if self.consistency == 'eventual' else acting

    async def _headers(self, fresh: bool) -> dict[str, str]:
        return {'Authorization': f'Bearer {await self._tokens.token(fresh=fresh)}'}

    def _adapter(self, answer: Any) -> TypeAdapter[Any]:
        if answer not in self._adapters:
            self._adapters[answer] = TypeAdapter(answer)
        return self._adapters[answer]


def _payload(body: Any) -> Any:
    """What a request sends: only the fields its caller gave, so a field left out takes the service's default."""
    return body.model_dump(mode='json', by_alias=True, exclude_unset=True) if isinstance(body, BaseModel) else body


def _no_answer(arguments: dict[str, Any]) -> ServiceUnavailable:
    """The error of a call that got no answer in time: the service, or its graph, gone quiet."""
    waited = arguments.get('timeout', HTTP_TIMEOUT)
    return ServiceUnavailable(504, f'No answer within {waited:g} seconds: the service or its graph may be down.')


def _retry_after(response: httpx.Response) -> float:
    try:
        return min(max(float(response.headers.get('Retry-After', '1')), 0.05), 5.0)
    except ValueError:
        return 1.0


def _detail(response: httpx.Response) -> str:
    try:
        detail = response.json().get('detail', '')
    except (ValueError, AttributeError):
        return response.text[:500]
    return detail if isinstance(detail, str) else json.dumps(detail)
