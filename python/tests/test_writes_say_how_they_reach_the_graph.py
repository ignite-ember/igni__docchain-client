"""Consistency: a write is strong unless asked to be eventual, and the client reads its own eventual writes.

Driven against a stand-in for the service (`httpx.MockTransport`), so what is on the wire is what is checked.
"""

from __future__ import annotations

import httpx
import pytest

from igni_artifacts_client import DocChain, ServiceUnavailable
from igni_artifacts_client.models import WriterGrant

URL = 'https://docchain.test'
VERSIONS = {'versions': [], 'head_n': 0}


class Service:
    def __init__(self, *answers: httpx.Response) -> None:
        self.answers = list(answers)
        self.seen: list[httpx.Request] = []

    def __call__(self, request: httpx.Request) -> httpx.Response:
        self.seen.append(request)
        return self.answers.pop(0) if self.answers else httpx.Response(200, json={})

    def client(self, **options) -> DocChain:
        return DocChain.with_token(
            URL, lambda: 'token-1', http=httpx.AsyncClient(transport=httpx.MockTransport(self)), **options
        )


def _written(seq: int | None = None) -> httpx.Response:
    return httpx.Response(200, json={'writers': ['cy@acme.test']}, headers={'X-DocChain-Seq': str(seq)} if seq else {})


async def test_a_write_is_strong_unless_asked():
    service = Service(_written())

    await service.client().chain.set_writers('plan', WriterGrant(writers=['cy@acme.test']))

    assert 'X-DocChain-Consistency' not in service.seen[0].headers


async def test_an_eventual_client_says_so_on_every_write_and_never_on_a_read():
    service = Service(_written(41), httpx.Response(200, json=VERSIONS))
    doc_chain = service.client(consistency='eventual')

    await doc_chain.chain.set_writers('plan', WriterGrant(writers=['cy@acme.test']))
    await doc_chain.chain.read('plan')

    write, read = service.seen
    assert write.headers['X-DocChain-Consistency'] == 'eventual'
    assert 'X-DocChain-Consistency' not in read.headers


async def test_a_view_is_eventual_and_the_client_reads_what_it_wrote():
    service = Service(_written(41), _written(42), httpx.Response(200, json=VERSIONS))
    doc_chain = service.client()
    bulk = doc_chain.with_consistency('eventual')

    await bulk.chain.set_writers('plan', WriterGrant(writers=['cy@acme.test']))
    await bulk.chain.set_writers('plan', WriterGrant(writers=['cy@acme.test']))
    await doc_chain.chain.read('plan')

    first, second, read = service.seen
    assert (first.headers['X-DocChain-Consistency'], second.headers['X-DocChain-Consistency']) == ('eventual',) * 2
    assert read.headers['X-DocChain-After'] == '42'
    assert doc_chain.last_change == bulk.last_change == 42
    assert doc_chain.consistency == 'strong'


async def test_a_client_that_wrote_nothing_eventual_does_not_wait():
    service = Service(_written(), httpx.Response(200, json=VERSIONS))
    doc_chain = service.client()

    await doc_chain.chain.set_writers('plan', WriterGrant(writers=['cy@acme.test']))
    await doc_chain.chain.read('plan')

    assert 'X-DocChain-After' not in service.seen[1].headers
    assert doc_chain.last_change == 0


async def test_reads_need_not_wait():
    service = Service(_written(7), httpx.Response(200, json=VERSIONS))
    doc_chain = service.client(consistency='eventual', reads_wait=False)

    await doc_chain.chain.set_writers('plan', WriterGrant(writers=['cy@acme.test']))
    await doc_chain.chain.read('plan')

    assert 'X-DocChain-After' not in service.seen[1].headers


async def test_a_read_told_to_come_back_does_and_then_gives_up():
    behind = httpx.Response(503, json={'detail': 'Change 7 is not in the graph yet.'}, headers={'Retry-After': '0'})
    service = Service(_written(7), behind, httpx.Response(200, json=VERSIONS))
    doc_chain = service.client(consistency='eventual')
    await doc_chain.chain.set_writers('plan', WriterGrant(writers=['cy@acme.test']))

    await doc_chain.chain.read('plan')
    later = Service(_written(8), *[behind] * 4)
    stuck = later.client(consistency='eventual')
    await stuck.chain.set_writers('plan', WriterGrant(writers=['cy@acme.test']))

    assert len(service.seen) == 3
    with pytest.raises(ServiceUnavailable, match='not in the graph yet'):
        await stuck.chain.read('plan')
    assert len(later.seen) == 5


def test_only_the_two_consistencies():
    with pytest.raises(ValueError, match="'strong' or 'eventual'"):
        DocChain.with_token(URL, lambda: 't', consistency='quick')  # type: ignore[arg-type]
