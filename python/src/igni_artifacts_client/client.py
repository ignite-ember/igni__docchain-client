"""DocChain, from your own code: every call of the client API, as a person, an app or one of its spaces.

    dc = DocChain.as_app(app, 'https://docchain.example.com')
    found = await dc.graph.search(q='rollback', project_id=project)
    rows = await dc.graph.cypher(
        GraphCypherQuery(cypher='MATCH (d:Document {name: $name}) RETURN d', parameters={'name': 'Runbook'})
    )

The calls are generated from the service's own description
(`igni_artifacts_client.api`). This adds where the token comes from, the
one retry after a refused token, the errors, the comment stream and the
document room.
"""

from __future__ import annotations

import json
from collections.abc import AsyncIterator, Awaitable, Callable
from typing import Any

import httpx
from pydantic import BaseModel, TypeAdapter

from igni_artifacts_client.api import ChainApi, DocChainApi, GraphApi
from igni_artifacts_client.errors import error_for
from igni_artifacts_client.room import DocumentRoom
from igni_artifacts_client.tokens.exchanged import Exchanged, ExchangesTokens
from igni_artifacts_client.tokens.inside_igni import InsideIgni
from igni_artifacts_client.tokens.source import TokenSource
from igni_artifacts_client.tokens.supplied import Supplied


class DocChain(DocChainApi):
    """One caller's way into one DocChain service."""

    def __init__(
        self,
        url: str | None,
        tokens: TokenSource,
        *,
        http: httpx.AsyncClient | None = None,
        timeout: float = 30.0,
    ) -> None:
        self._url = url.rstrip('/') if url else None
        self._tokens = tokens
        self._http = http or httpx.AsyncClient(timeout=timeout)
        self._owns_http = http is None
        self._adapters: dict[Any, TypeAdapter[Any]] = {}
        self.chain = ChainApi(self._call)
        self.graph = GraphApi(self._call)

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

    async def _call(
        self,
        method: str,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        body: Any = None,
        answer: Any = None,
        kind: str = 'json',
    ) -> Any:
        query = {name: value for name, value in (params or {}).items() if value is not None}
        payload = (
            body.model_dump(mode='json', by_alias=True, exclude_unset=True) if isinstance(body, BaseModel) else body
        )
        response = await self._send(method, path, params=query, json=payload)
        if kind == 'none' or response.status_code == 204:
            return None
        if kind == 'text':
            return response.text
        if answer is None:
            return response.json()
        return self._adapter(answer).validate_python(response.json())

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

    async def room(self, slug: str) -> DocumentRoom:
        """The document's room, joined: who is in it, and its live edits. Needs the `room` extra."""
        base = await self.base_url()
        socket = base.replace('https://', 'wss://', 1).replace('http://', 'ws://', 1)
        return await DocumentRoom.join(f'{socket}/v1/docchain/shared/{slug}/room', await self._tokens.token())

    async def _send(self, method: str, path: str, **arguments: Any) -> httpx.Response:
        url = f'{await self.base_url()}{path}'
        response = await self._http.request(method, url, headers=await self._headers(False), **arguments)
        if response.status_code == 401:
            response = await self._http.request(method, url, headers=await self._headers(True), **arguments)
        if response.status_code >= 400:
            raise error_for(response.status_code, _detail(response))
        return response

    async def _headers(self, fresh: bool) -> dict[str, str]:
        return {'Authorization': f'Bearer {await self._tokens.token(fresh=fresh)}'}

    def _adapter(self, answer: Any) -> TypeAdapter[Any]:
        if answer not in self._adapters:
            self._adapters[answer] = TypeAdapter(answer)
        return self._adapters[answer]


def _detail(response: httpx.Response) -> str:
    try:
        detail = response.json().get('detail', '')
    except (ValueError, AttributeError):
        return response.text[:500]
    return detail if isinstance(detail, str) else json.dumps(detail)
