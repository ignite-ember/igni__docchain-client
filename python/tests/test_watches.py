"""Watches: made and changed by their owner, and followed: what is waiting, then again each time the stream says so.

Driven against a stand-in for the service (`httpx.MockTransport`), so what is on the wire is what is checked.
"""

from __future__ import annotations

import json

import httpx

from igni_artifacts_client import DocChain
from igni_artifacts_client.models import NewWatch

URL = 'https://docchain.test'
WATCH = {
    'id': 'w-1',
    'name': 'High and open',
    'project_id': 'p-1',
    'type_id': 't-1',
    'document_ids': [],
    'condition': None,
    'fires': 'entering',
    'notify': ['group:g-1'],
    'state': 'active',
    'version': 1,
    'created_at': '2026-12-20T09:00:00Z',
}


def _event(seq: int) -> dict:
    return {
        'seq': seq,
        'at': '2026-12-20T09:14:03Z',
        'watch_id': 'w-1',
        'event': 'entering',
        'document_id': f'd{seq}',
        'slug': f's{seq}',
        'n': 2,
    }


class Service:
    def __init__(self, pulls: list[dict]) -> None:
        self.pulls = pulls
        self.seen: list[httpx.Request] = []

    def __call__(self, request: httpx.Request) -> httpx.Response:
        self.seen.append(request)
        if request.url.path == '/v1/docchain/watches':
            return httpx.Response(201, json=WATCH)
        if request.url.path == '/v1/docchain/watches/stream':
            # Connected, then told twice to pull, then closed.
            return httpx.Response(
                200, text='event: sync\ndata: {}\n\nevent: sync\ndata: {}\n\nevent: sync\ndata: {}\n\n'
            )
        return httpx.Response(200, json=self.pulls.pop(0) if self.pulls else {'events': [], 'next': 99})

    def client(self) -> DocChain:
        return DocChain.with_token(URL, lambda: 'token-1', http=httpx.AsyncClient(transport=httpx.MockTransport(self)))


async def test_a_watch_is_made_as_written():
    service = Service([])
    body = NewWatch.model_validate(
        {
            'name': 'High and open',
            'project_id': 'p-1',
            'type_id': 't-1',
            'condition': {'all': [{'field': 'impact', 'op': 'gte', 'value': 4}, {'state': ['open']}]},
            'notify': ['group:g-1', 'field:owner'],
        }
    )

    made = await service.client().watches.create(body)

    (request,) = service.seen
    assert (request.method, request.url.path) == ('POST', '/v1/docchain/watches')
    assert json.loads(request.content)['notify'] == ['group:g-1', 'field:owner']
    assert made.id == 'w-1'


async def test_following_reads_what_waits_then_again_each_time_it_is_told():
    service = Service(
        [
            {'events': [_event(1), _event(2)], 'next': 2},  # waiting when it connected
            {'events': [], 'next': 2},  # drained
            {'events': [_event(3)], 'next': 5},  # told to pull: one for me, one passed over
            {'events': [], 'next': 5},
        ]
    )

    batches = []
    async for batch in service.client().follow_watches(after=0):
        batches.append(batch)
        if len(batches) == 2:
            break

    assert [[e.seq for e in b.events] for b in batches] == [[1, 2], [3]]
    assert [b.next for b in batches] == [2, 5]
    pulls = [r.url.params.get('after') for r in service.seen if r.url.path == '/v1/docchain/watches/events']
    # Stopped after the second batch: no pull is made that nobody reads.
    assert pulls == ['0', '2', '2']
