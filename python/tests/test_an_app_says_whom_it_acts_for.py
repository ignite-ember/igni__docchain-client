"""An app's client acting for somebody says so on every call, and the client it came from does not.

Driven against a stand-in for the service (`httpx.MockTransport`), so what is on the wire is what is checked.
"""

from __future__ import annotations

import httpx

from doc_chain import DocChain
from doc_chain.models import WriterGrant

URL = 'https://docchain.test'
VERSIONS = {'versions': [], 'head_n': 0}

ACTING_FOR = 'X-DocChain-Acting-For'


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


async def test_every_call_of_the_view_says_whom_it_acts_for_and_the_client_none():
    service = Service(_written(), httpx.Response(200, json=VERSIONS), _written())
    doc_chain = service.client()
    for_ada = doc_chain.acting_for('u_ada')

    await for_ada.chain.set_writers('plan', WriterGrant(writers=['cy@acme.test']))
    await for_ada.chain.read('plan')
    await doc_chain.chain.set_writers('plan', WriterGrant(writers=['cy@acme.test']))

    write, read, own = service.seen
    assert write.headers[ACTING_FOR] == 'u_ada'
    assert read.headers[ACTING_FOR] == 'u_ada'
    assert ACTING_FOR not in own.headers


async def test_it_keeps_the_client_s_consistency_and_an_eventual_view_keeps_whom_it_acts_for():
    service = Service(_written(41), _written(42))
    for_ada = service.client(consistency='eventual').acting_for('u_ada')

    await for_ada.chain.set_writers('plan', WriterGrant(writers=['cy@acme.test']))
    await for_ada.with_consistency('strong').chain.set_writers('plan', WriterGrant(writers=['cy@acme.test']))

    eventual, strong = service.seen
    assert (eventual.headers['X-DocChain-Consistency'], eventual.headers[ACTING_FOR]) == ('eventual', 'u_ada')
    assert 'X-DocChain-Consistency' not in strong.headers and strong.headers[ACTING_FOR] == 'u_ada'
