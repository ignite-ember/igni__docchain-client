"""Bulk calls: many documents in one request, on the wire as the service takes them (`docs/BULK.md` in DocChain).

Driven against a stand-in for the service (`httpx.MockTransport`), so what is on the wire is what is checked.
"""

from __future__ import annotations

import json

import httpx

from igni_artifacts_client import DocChain
from igni_artifacts_client.models import BulkAccess, BulkDelete, BulkDocuments, BulkVersions

URL = 'https://docchain.test'


class Service:
    def __init__(self, answer: dict) -> None:
        self.answer = answer
        self.seen: list[httpx.Request] = []

    def __call__(self, request: httpx.Request) -> httpx.Response:
        self.seen.append(request)
        return httpx.Response(200, json=self.answer, headers={'X-DocChain-Seq': '7'})

    def client(self, **options) -> DocChain:
        return DocChain.with_token(
            URL, lambda: 'token-1', http=httpx.AsyncClient(transport=httpx.MockTransport(self)), **options
        )


async def test_documents_go_to_their_project_in_one_request():
    service = Service({'documents': [{'doc_id': 'a', 'slug': 's-a', 'n': 1}, {'doc_id': 'b', 'slug': 's-b', 'n': 0}]})
    body = BulkDocuments.model_validate(
        {'documents': [{'doc_id': 'a', 'title': 'A', 'content': '# A\n'}, {'doc_id': 'b', 'title': 'B'}]}
    )

    done = await service.client().bulk_documents('p-1', body)

    (request,) = service.seen
    assert (request.method, request.url.path) == ('POST', '/v1/docchain/projects/p-1/bulk/documents')
    assert [d['doc_id'] for d in json.loads(request.content)['documents']] == ['a', 'b']
    assert [(d.slug, d.n) for d in done.documents] == [('s-a', 1), ('s-b', 0)]


async def test_versions_access_and_deletes_are_one_request_each():
    calls = [
        ('bulk_versions', BulkVersions.model_validate({'versions': [{'slug': 's', 'base_n': 1, 'content': 'x'}]})),
        ('bulk_access', BulkAccess.model_validate({'documents': [{'slug': 's', 'readers': ['bob@acme.test']}]})),
        ('bulk_delete', BulkDelete.model_validate({'slugs': ['s', 't']})),
    ]
    answers = {
        'bulk_versions': {'versions': [{'slug': 's', 'n': 2, 'head_n': 2}]},
        'bulk_access': {'slugs': ['s']},
        'bulk_delete': {'slugs': ['s', 't']},
    }
    wire = {
        'bulk_versions': ('POST', '/v1/docchain/bulk/versions'),
        'bulk_access': ('PUT', '/v1/docchain/bulk/access'),
        'bulk_delete': ('POST', '/v1/docchain/bulk/delete'),
    }
    for name, body in calls:
        service = Service(answers[name])

        await getattr(service.client(), name)(body)

        (request,) = service.seen
        assert (request.method, request.url.path) == wire[name], name


async def test_an_eventual_client_says_so_on_a_bulk_write_too():
    service = Service({'slugs': ['s']})

    await service.client(consistency='eventual').bulk_delete(BulkDelete.model_validate({'slugs': ['s']}))

    assert service.seen[0].headers['X-DocChain-Consistency'] == 'eventual'
