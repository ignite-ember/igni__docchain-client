"""A page asks its SQL statements as one read (`sql.query_many`): one request, each statement's answer in the order
asked, one refused saying why in its own answer, and a busy service asked again when it says.

Driven against a stand-in for the service (`httpx.MockTransport`), so what is on the wire is what is checked.
"""

from __future__ import annotations

import json

import httpx

from doc_chain import DocChain
from doc_chain.models import SqlBatch

URL = 'https://docchain.test'
ANSWER = {'columns': ['title', 'impact'], 'rows': [['Fire', 2]], 'truncated': False, 'error': ''}


class Service:
    def __init__(self, *answers: httpx.Response) -> None:
        self.answers = list(answers)
        self.seen: list[httpx.Request] = []

    def __call__(self, request: httpx.Request) -> httpx.Response:
        self.seen.append(request)
        return self.answers.pop(0)

    def client(self) -> DocChain:
        return DocChain.with_token(URL, lambda: 'token-1', http=httpx.AsyncClient(transport=httpx.MockTransport(self)))


BATCH = SqlBatch.model_validate(
    {
        'queries': [
            {'sql': 'SELECT title, impact FROM risks ORDER BY title'},
            {'sql': 'SELECT title FROM risks WHERE impact > :least', 'parameters': {'least': 3}},
        ],
        'project_id': 'p-1',
        'max_rows': 100,
    }
)


async def test_a_batch_is_one_request_and_each_answer_comes_back_in_order():
    refused = {'columns': [], 'rows': [], 'truncated': False, 'error': 'Only one SELECT is read.'}
    service = Service(httpx.Response(200, json={'answers': [ANSWER, refused]}))

    answers = await service.client().sql.query_many(BATCH)

    (request,) = service.seen
    sent = json.loads(request.content)
    assert (request.method, request.url.path) == ('POST', '/v1/docchain/sql/many')
    assert sent['queries'][1]['parameters'] == {'least': 3}
    assert (sent['project_id'], sent['max_rows']) == ('p-1', 100)
    assert answers.answers[0].rows == [['Fire', 2]] and answers.answers[0].columns == ['title', 'impact']
    assert answers.answers[1].error == 'Only one SELECT is read.'


async def test_a_busy_service_is_asked_again_when_it_says():
    busy = httpx.Response(429, json={'detail': 'Too many reads.'}, headers={'Retry-After': '0.05'})
    service = Service(busy, httpx.Response(200, json={'answers': [ANSWER, ANSWER]}))

    answers = await service.client().sql.query_many(BATCH)

    assert len(service.seen) == 2
    assert [a.rows for a in answers.answers] == [[['Fire', 2]], [['Fire', 2]]]
