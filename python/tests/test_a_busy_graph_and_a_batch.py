"""A graph busy with queries over everything says when to come back; a dashboard asks its queries as one.

Driven against a stand-in for the service (`httpx.MockTransport`), so what is on the wire is what is checked.
"""

from __future__ import annotations

import json

import httpx
import pytest

from igni_artifacts_client import Busy, DocChain
from igni_artifacts_client.models import GraphCypherBatch, GraphCypherQuery

URL = 'https://docchain.test'
ANSWER = {'columns': ['n'], 'rows': [{'n': 3}], 'truncated': False, 'error': '', 'retry_after': None}


class Service:
    def __init__(self, *answers: httpx.Response) -> None:
        self.answers = list(answers)
        self.seen: list[httpx.Request] = []

    def __call__(self, request: httpx.Request) -> httpx.Response:
        self.seen.append(request)
        return self.answers.pop(0)

    def client(self) -> DocChain:
        return DocChain.with_token(URL, lambda: 'token-1', http=httpx.AsyncClient(transport=httpx.MockTransport(self)))


def _busy() -> httpx.Response:
    return httpx.Response(429, json={'detail': 'The graph is busy.'}, headers={'Retry-After': '0.05'})


QUERY = GraphCypherQuery(cypher='MATCH (a:Document) RETURN count(a) AS n')


async def test_a_busy_graph_is_asked_again_when_it_says():
    service = Service(_busy(), httpx.Response(200, json=ANSWER))

    answer = await service.client().graph.cypher(QUERY)

    assert answer.rows == [{'n': 3}]
    assert len(service.seen) == 2


async def test_a_graph_still_busy_is_said_with_when_to_come_back():
    service = Service(*[_busy() for _ in range(4)])

    with pytest.raises(Busy) as raised:
        await service.client().graph.cypher(QUERY)

    assert raised.value.status == 429
    assert raised.value.retry_after == 0.05


async def test_a_batch_is_one_request_and_each_answer_comes_back():
    service = Service(httpx.Response(200, json={'answers': [ANSWER, {**ANSWER, 'rows': []}]}))
    batch = GraphCypherBatch.model_validate(
        {
            'queries': [
                {'cypher': 'MATCH (a:Risk) RETURN count(a) AS n'},
                {'cypher': 'MATCH (a:Risk {state: $s}) RETURN a.name AS name', 'parameters': {'s': 'open'}},
            ],
            'project_id': 'p-1',
        }
    )

    answers = await service.client().graph.cypher_many(batch)

    (request,) = service.seen
    assert (request.method, request.url.path) == ('POST', '/v1/docchain/graph/cypher/many')
    assert json.loads(request.content)['queries'][1]['parameters'] == {'s': 'open'}
    assert [a.rows for a in answers.answers] == [[{'n': 3}], []]
