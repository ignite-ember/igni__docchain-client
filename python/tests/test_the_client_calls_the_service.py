"""The client sends each call with the caller's token, retries a refused one once, and says no as the service did.

Driven against a stand-in for the service (`httpx.MockTransport`), so what
is on the wire is what is checked.
"""

from __future__ import annotations

import json
from typing import Any

import httpx
import pytest
from pydantic import ValidationError

from igni_artifacts_client import Conflict, DocChain, Invalid, NotAllowed, NotSignedIn, ServiceUnavailable
from igni_artifacts_client.models import GrantView, PostComment, SearchResults

URL = 'https://docchain.test'


class Service:
    """A stand-in that records each request and answers from a script."""

    def __init__(self, *answers: httpx.Response) -> None:
        self.answers = list(answers)
        self.seen: list[httpx.Request] = []

    def __call__(self, request: httpx.Request) -> httpx.Response:
        self.seen.append(request)
        return self.answers.pop(0) if self.answers else httpx.Response(200, json={})

    def client(self, supply: Any = 'token-1') -> DocChain:
        tokens = supply if callable(supply) else (lambda: supply)
        return DocChain.with_token(URL, tokens, http=httpx.AsyncClient(transport=httpx.MockTransport(self)))


class Tokens:
    """Hands out token-1, token-2, …; counts the fresh ones asked for."""

    def __init__(self) -> None:
        self.issued = 0

    async def token(self, *, fresh: bool = False) -> str:
        self.issued += 1
        return f'token-{self.issued}'


async def test_each_call_carries_the_token_and_reaches_its_path():
    service = Service(httpx.Response(200, json={'hits': [], 'available': True}))

    found = await service.client().graph.search(q='rollback', project_id='p-1')

    [request] = service.seen
    assert isinstance(found, SearchResults)
    assert request.headers['Authorization'] == 'Bearer token-1'
    assert request.url.path == '/v1/docchain/shared/search'
    assert dict(request.url.params) == {'q': 'rollback', 'limit': '10', 'project_id': 'p-1'}


async def test_a_path_segment_is_encoded():
    service = Service(httpx.Response(204))

    await service.client().chain.delete('a/b c')

    assert service.seen[0].url.raw_path == b'/v1/docchain/shared/a%2Fb%20c'


async def test_a_query_left_unset_is_not_sent():
    service = Service(httpx.Response(200, json={'comments': [], 'cursor': None}))

    await service.client().sync_comments()

    assert 'since' not in service.seen[0].url.params


async def test_a_body_is_sent_as_its_model_says_with_only_what_was_set():
    service = Service(httpx.Response(204))

    await service.client().grant_view('doc', GrantView(identity='app:helpdesk'))

    assert json.loads(service.seen[0].content) == {'identity': 'app:helpdesk'}


async def test_a_body_leaves_out_what_was_not_set():
    service = Service(httpx.Response(200, json={}))

    with pytest.raises(ValidationError):  # the stand-in's empty answer is not a comment
        await service.client().post_comment('doc', PostComment(version=2, body='Still right?'))

    assert json.loads(service.seen[0].content) == {'version': 2, 'body': 'Still right?'}


async def test_no_content_is_none():
    service = Service(httpx.Response(204))

    assert await service.client().chain.delete('doc') is None


async def test_a_published_page_is_its_text():
    service = Service(httpx.Response(200, text='<p>hi</p>', headers={'content-type': 'text/html'}))

    assert await service.client().chain.page('doc') == '<p>hi</p>'


async def test_a_refused_token_is_replaced_once():
    service = Service(httpx.Response(401, json={'detail': 'expired'}), httpx.Response(200, json={'people': []}))
    tokens = Tokens()

    client = DocChain(URL, tokens, http=httpx.AsyncClient(transport=httpx.MockTransport(service)))
    await client.colleagues()

    assert [r.headers['Authorization'] for r in service.seen] == ['Bearer token-1', 'Bearer token-2']


async def test_a_token_refused_twice_is_not_signed_in():
    service = Service(httpx.Response(401, json={'detail': 'no'}), httpx.Response(401, json={'detail': 'still no'}))

    with pytest.raises(NotSignedIn) as refused:
        await service.client().colleagues()

    assert (refused.value.status, refused.value.detail) == (401, 'still no')
    assert len(service.seen) == 2


@pytest.mark.parametrize(
    ('status', 'error'),
    [(403, NotAllowed), (404, NotAllowed), (409, Conflict), (422, Invalid), (400, Invalid), (503, ServiceUnavailable)],
)
async def test_each_refusal_is_its_error(status, error):
    service = Service(httpx.Response(status, json={'detail': 'why'}))

    with pytest.raises(error) as refused:
        await service.client().read_project('p-1')

    assert refused.value.detail == 'why'


async def test_an_async_supplier_is_awaited():
    async def supply() -> str:
        return 'from-a-vault'

    service = Service(httpx.Response(200, json={'people': []}))

    await service.client(supply).colleagues()

    assert service.seen[0].headers['Authorization'] == 'Bearer from-a-vault'


async def test_the_comment_stream_yields_each_cursor():
    stream = (
        'id: c-1\nevent: sync\ndata: {"cursor": "c-1"}\n\n'
        ': keepalive\n\n'
        'id: c-2\nevent: sync\ndata: {"cursor": "c-2"}\n\n'
    )
    service = Service(httpx.Response(200, text=stream, headers={'content-type': 'text/event-stream'}))

    cursors = [cursor async for cursor in service.client().comment_events(since='c-0')]

    assert cursors == ['c-1', 'c-2']
    assert service.seen[0].headers['Last-Event-ID'] == 'c-0'
