"""A document's files: announced, sent, and read through a link that carries no token.

Driven against a stand-in for the service (`httpx.MockTransport`), so what is on the wire is what is checked.
"""

from __future__ import annotations

import json
from pathlib import Path

import httpx
import pytest

from doc_chain import Conflict, DocChain, ServiceUnavailable
from doc_chain.models import FileRow, NewFileStore

URL = 'https://docchain.test'
LINK = 'https://files.docchain.test/v1/docchain/files/once'
ROW = {
    'id': 'f-1',
    'name': 'report.pdf',
    'content_type': 'application/pdf',
    'size': 5,
    'sha256': 'aa',
    'checked': 'not_checked',
    'stored': True,
}


class Service:
    """Answers every call about files; `refusals` are given first, one a request to the path they name."""

    def __init__(self, **refusals: httpx.Response) -> None:
        self.refusals = refusals
        self.seen: list[tuple[httpx.Request, bytes]] = []
        self.tokens = 0

    async def __call__(self, request: httpx.Request) -> httpx.Response:
        self.seen.append((request, await request.aread()))
        last = request.url.path.rsplit('/', 1)[-1]
        if refused := self.refusals.pop(last, None):
            return refused
        if last == 'link':
            expires = '2027-01-01T00:01:00Z'
            return httpx.Response(
                200,
                json={'url': LINK, 'expires_at': expires, 'name': 'a', 'size': 5, 'content_type': 'application/pdf'},
            )
        if last == 'once':
            return httpx.Response(200, content=b'hello')
        return httpx.Response(200, json=ROW)

    def client(self) -> DocChain:
        def token() -> str:
            self.tokens += 1
            return f'token-{self.tokens}'

        return DocChain.with_token(URL, token, http=httpx.AsyncClient(transport=httpx.MockTransport(self)))


async def test_a_file_on_disk_is_announced_then_sent(tmp_path: Path):
    service = Service()
    (tmp_path / 'report.pdf').write_bytes(b'hello')

    kept = await service.client().files.add('s-1', tmp_path / 'report.pdf', about='cy@acme.test')

    (announced, said), (sent, content) = service.seen
    assert (announced.method, announced.url.path) == ('POST', '/v1/docchain/shared/s-1/files')
    assert json.loads(said) == {
        'name': 'report.pdf',
        'content_type': 'application/pdf',
        'size': 5,
        'about': 'cy@acme.test',
    }
    assert (sent.method, sent.url.path) == ('PUT', '/v1/docchain/shared/s-1/files/f-1/content')
    assert content == b'hello' and sent.headers['Content-Length'] == '5'
    assert sent.headers['Content-Type'] == 'application/octet-stream' and 'Transfer-Encoding' not in sent.headers
    assert kept.id == 'f-1'


async def test_a_file_refused_for_its_token_is_sent_again_whole(tmp_path: Path):
    service = Service(content=httpx.Response(401))
    (tmp_path / 'report.pdf').write_bytes(b'hello')

    await service.client().files.add('s-1', tmp_path / 'report.pdf')

    first, second = service.seen[1:]
    assert first[1] == second[1] == b'hello'
    assert first[0].headers['Authorization'] != second[0].headers['Authorization']


async def test_bytes_need_a_name():
    service = Service()

    with pytest.raises(ValueError, match='needs a name'):
        await service.client().files.add('s-1', b'hello')

    assert service.seen == []


async def test_a_refusal_keeps_what_the_service_said():
    none = Service(files=httpx.Response(409, json={'detail': 'Your organisation has no file store.'}))
    away = Service(content=httpx.Response(503, json={'detail': 'The file store cannot be reached.'}))

    with pytest.raises(Conflict, match='no file store'):
        await none.client().files.add('s-1', b'hello', name='a.txt')
    with pytest.raises(ServiceUnavailable, match='cannot be reached'):
        await away.client().files.add('s-1', b'hello', name='a.txt')


async def test_a_file_is_read_through_its_link_without_the_token(tmp_path: Path):
    service = Service()
    client = service.client()

    assert await client.files.read('s-1', FileRow.model_validate(ROW)) == b'hello'
    await client.files.save('s-1', 'f-1', tmp_path / 'copy.pdf')

    asked = [request for request, _ in service.seen]
    assert [r.url.path for r in asked[:2]] == ['/v1/docchain/shared/s-1/files/f-1/link', '/v1/docchain/files/once']
    assert all('Authorization' not in r.headers for r in asked if str(r.url) == LINK)
    assert [p.name for p in tmp_path.iterdir()] == ['copy.pdf']
    assert (tmp_path / 'copy.pdf').read_bytes() == b'hello'


async def test_a_file_that_cannot_be_read_leaves_nothing_behind(tmp_path: Path):
    service = Service(once=httpx.Response(503, json={'detail': 'The file store cannot be reached.'}))

    with pytest.raises(ServiceUnavailable):
        await service.client().files.save('s-1', 'f-1', tmp_path / 'copy.pdf')

    assert list(tmp_path.iterdir()) == []


async def test_a_stores_keys_are_sent_as_they_are():
    status = {'connected': True, 'max_bytes': 1, 'scanned': False}
    service = Service(**{'file-store': httpx.Response(200, json=status)})
    store = NewFileStore(endpoint='https://s3.test', bucket='papers', access_key='key', secret_key='secret')

    assert (await service.client().files.connect_store(store)).connected

    assert json.loads(service.seen[0][1])['secret_key'] == 'secret'
