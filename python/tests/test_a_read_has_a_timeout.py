"""A read you write yourself runs for the client's `timeout` (10 s unless set) unless it says its own; `None` runs it
for as long as it takes. The client waits a little past it, so the service's own answer that it stopped comes first,
and a service that never answers is an error, not a wait for ever. An answer that streams is `Lines`.

Driven against a stand-in for the service (`httpx.MockTransport`), so what is on the wire is what is checked.
"""

from __future__ import annotations

import json
from typing import Any

import httpx
import pytest

from doc_chain import Busy, DocChain, Invalid, ServiceUnavailable
from doc_chain.models import GraphCypherBatch, GraphCypherQuery, RunSavedQuery, SavedQueryBatch, SqlQuery

URL = 'https://docchain.test'


class Service:
    """A stand-in that records each request and answers from a script."""

    def __init__(self, *answers: httpx.Response | Exception) -> None:
        self.answers = list(answers)
        self.seen: list[httpx.Request] = []

    def __call__(self, request: httpx.Request) -> httpx.Response:
        self.seen.append(request)
        answer = self.answers.pop(0) if self.answers else httpx.Response(200, json={'columns': [], 'rows': []})
        if isinstance(answer, Exception):
            raise answer
        return answer

    def client(self, **options: Any) -> DocChain:
        transport = httpx.AsyncClient(transport=httpx.MockTransport(self))
        return DocChain.with_token(URL, lambda: 'token-1', http=transport, **options)


def _sent(request: httpx.Request) -> dict[str, Any]:
    return json.loads(request.content)


def _waited(request: httpx.Request) -> float | None:
    """How long the client would wait for the answer, as httpx was told."""
    return request.extensions['timeout']['read']


def _lines(*values: object) -> httpx.Response:
    return httpx.Response(200, content='\n'.join(json.dumps(v) for v in values).encode() + b'\n')


class TestTheClientsTimeout:
    async def test_a_read_that_says_none_runs_for_ten_seconds(self):
        service = Service()

        await service.client().graph.cypher(GraphCypherQuery(cypher='RETURN 1'))

        [request] = service.seen
        assert _sent(request)['timeout'] == 10.0
        assert _waited(request) == 15.0

    async def test_the_client_may_set_its_own(self):
        service = Service()

        await service.client(timeout=60).graph.cypher(GraphCypherQuery(cypher='RETURN 1'))

        assert _sent(service.seen[0])['timeout'] == 60
        assert _waited(service.seen[0]) == 65

    async def test_a_client_of_no_timeout_lets_its_reads_run_as_long_as_they_take(self):
        service = Service()

        await service.client(timeout=None).graph.cypher(GraphCypherQuery(cypher='RETURN 1'))

        assert _sent(service.seen[0])['timeout'] is None
        assert _waited(service.seen[0]) is None

    @pytest.mark.parametrize(
        'call',
        [
            lambda dc: dc.graph.cypher_many(GraphCypherBatch(queries=[{'cypher': 'RETURN 1'}])),
            lambda dc: dc.graph.run_query('p-1', 'high', RunSavedQuery()),
            lambda dc: dc.graph.run_queries('p-1', SavedQueryBatch(queries=[{'name': 'high'}])),
            lambda dc: dc.sql.query(SqlQuery(sql='SELECT 1')).all(),
            lambda dc: dc.graph.cypher_stream(GraphCypherQuery(cypher='RETURN 1')).all(),
        ],
        ids=['cypher_many', 'run_query', 'run_queries', 'sql', 'cypher_stream'],
    )
    async def test_every_read_you_write_takes_it(self, call):
        service = Service(_lines({'columns': []}, {'rows': 0}))

        try:
            await call(service.client(timeout=7))
        except Exception:  # noqa: BLE001 - only what was sent is checked
            pass

        assert _sent(service.seen[0])['timeout'] == 7
        assert _waited(service.seen[0]) == 12

    async def test_its_views_keep_it(self):
        service = Service()
        client = service.client(timeout=3)

        await client.with_consistency('eventual').graph.cypher(GraphCypherQuery(cypher='RETURN 1'))
        await client.acting_for('u-1').graph.cypher(GraphCypherQuery(cypher='RETURN 1'))

        assert [_sent(r)['timeout'] for r in service.seen] == [3, 3]

    async def test_any_other_call_sends_none_and_waits_as_its_connection_does(self):
        service = Service(httpx.Response(200, json={'hits': [], 'available': True}))
        connection = httpx.AsyncClient(transport=httpx.MockTransport(service), timeout=30.0)

        await DocChain.with_token(URL, lambda: 't', http=connection, timeout=2).graph.search(q='x', project_id='p-1')

        [request] = service.seen
        assert 'timeout' not in request.url.params
        assert _waited(request) == 30.0

    async def test_its_own_connection_waits_thirty_seconds_for_any_other_call(self):
        assert DocChain.with_token(URL, lambda: 't')._http.timeout.read == 30.0


class TestOneReadsOwn:
    async def test_a_read_may_say_its_own(self):
        service = Service()

        await service.client(timeout=60).graph.cypher(GraphCypherQuery(cypher='RETURN 1', timeout=2))

        assert _sent(service.seen[0])['timeout'] == 2
        assert _waited(service.seen[0]) == 7

    async def test_a_read_of_no_timeout_runs_as_long_as_it_takes(self):
        service = Service()

        await service.client().graph.cypher(GraphCypherQuery(cypher='RETURN 1', timeout=None))

        assert _sent(service.seen[0])['timeout'] is None
        assert _waited(service.seen[0]) is None

    async def test_the_query_given_is_left_as_it_was(self):
        service = Service()
        query = GraphCypherQuery(cypher='RETURN 1')

        await service.client().graph.cypher(query)

        assert query.timeout is None and 'timeout' not in query.model_fields_set


class TestNoAnswerInTime:
    async def test_a_read_the_service_never_answers_is_unavailable(self):
        service = Service(httpx.ReadTimeout('quiet'))

        with pytest.raises(ServiceUnavailable) as raised:
            await service.client(timeout=2).graph.cypher(GraphCypherQuery(cypher='RETURN 1'))

        assert raised.value.status == 504 and 'within 7 seconds' in raised.value.detail

    async def test_a_streamed_read_the_service_never_answers_is_unavailable(self):
        service = Service(httpx.ReadTimeout('quiet'))

        with pytest.raises(ServiceUnavailable):
            await service.client().sql.query(SqlQuery(sql='SELECT 1')).all()


class TestAnAnswerThatStreams:
    async def test_each_row_comes_as_its_columns(self):
        service = Service(_lines({'columns': ['title', 'n']}, ['Fire', 1], ['Hail', 2], {'rows': 2}))

        lines = service.client().sql.query(SqlQuery(sql='SELECT title, n FROM bi.documents'))
        rows = [row async for row in lines]

        assert rows == [{'title': 'Fire', 'n': 1}, {'title': 'Hail', 'n': 2}]
        assert lines.columns == ['title', 'n'] and lines.count == 2 and lines.truncated is False
        assert service.seen[0].headers['Accept'] == 'application/x-ndjson'
        assert service.seen[0].url.path == '/v1/docchain/sql'

    async def test_all_collects_them_and_says_when_max_rows_cut_them(self):
        service = Service(_lines({'columns': ['id']}, ['a'], {'rows': 1, 'truncated': True}))

        lines = service.client().graph.cypher_stream(GraphCypherQuery(cypher='MATCH (d) RETURN d.id AS id'))

        assert await lines.all() == [{'id': 'a'}]
        assert lines.truncated is True
        assert service.seen[0].url.path == '/v1/docchain/graph/cypher'

    async def test_nothing_is_asked_until_it_is_read_and_it_is_read_once(self):
        service = Service(_lines({'columns': []}, {'rows': 0}))
        lines = service.client().sql.query(SqlQuery(sql='SELECT 1'))

        assert service.seen == []
        await lines.all()
        with pytest.raises(RuntimeError):
            await lines.all()

    async def test_a_read_failing_after_rows_left_raises_once_they_are_given(self):
        service = Service(_lines({'columns': ['n']}, [1], {'rows': 1, 'error': 'The query ran for longer than 2 s.'}))
        given = []

        with pytest.raises(Invalid) as raised:
            async for row in service.client().sql.query(SqlQuery(sql='SELECT n')):
                given.append(row)

        assert given == [{'n': 1}] and 'longer than 2 s' in raised.value.detail

    async def test_a_refusal_before_the_first_line_is_raised(self):
        service = Service(httpx.Response(400, json={'detail': 'Only SELECT.'}))

        with pytest.raises(Invalid) as raised:
            await service.client().sql.query(SqlQuery(sql='DELETE FROM x')).all()

        assert raised.value.detail == 'Only SELECT.'

    async def test_a_refused_token_is_replaced_once(self):
        tokens = iter(['old', 'new'])
        service = Service(httpx.Response(401, json={'detail': 'expired'}), _lines({'columns': []}, {'rows': 0}))
        transport = httpx.AsyncClient(transport=httpx.MockTransport(service))
        client = DocChain.with_token(URL, lambda: next(tokens), http=transport)

        await client.sql.query(SqlQuery(sql='SELECT 1')).all()

        assert [r.headers['Authorization'] for r in service.seen] == ['Bearer old', 'Bearer new']

    async def test_a_busy_graph_is_asked_again_as_it_says_then_raised(self):
        busy = httpx.Response(429, json={'detail': 'busy'}, headers={'Retry-After': '0'})
        service = Service(busy, _lines({'columns': []}, {'rows': 0}))

        await service.client().sql.query(SqlQuery(sql='SELECT 1')).all()
        assert len(service.seen) == 2

        always = Service(*[httpx.Response(429, json={'detail': 'busy'}, headers={'Retry-After': '0'})] * 5)
        with pytest.raises(Busy):
            await always.client().sql.query(SqlQuery(sql='SELECT 1')).all()
