"""A token as an app, a space or a person through igni-client's exchange, or from igni's loopback door.

`as_app`, `as_space` and `as_person` ask the identity for a token whose
audience is DocChain's URL. `inside_igni` asks igni's door with its secret,
calls the service the door names, and asks for another token after a refusal.
"""

from __future__ import annotations

import httpx
import pytest

from igni_artifacts_client import DocChain, NotSignedIn
from igni_artifacts_client.tokens.inside_igni import InsideIgni

URL = 'https://docchain.test'
DOOR = 'http://127.0.0.1:7100/token'


class Identity:
    """igni-client's App, Space, Person or ApiKey, as the client uses them."""

    def __init__(self) -> None:
        self.audiences: list[str] = []

    async def token_for(self, audience: str) -> str:
        self.audiences.append(audience)
        return 'exchanged'


@pytest.mark.parametrize('constructor', ['as_app', 'as_space', 'as_person'])
async def test_an_identity_is_asked_for_a_token_for_the_services_url(constructor):
    identity = Identity()
    seen: list[httpx.Request] = []

    def service(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        return httpx.Response(200, json={'people': []})

    client = getattr(DocChain, constructor)(
        identity, URL, http=httpx.AsyncClient(transport=httpx.MockTransport(service))
    )
    await client.colleagues()

    assert identity.audiences == [URL]
    assert seen[0].headers['Authorization'] == 'Bearer exchanged'


async def test_inside_igni_the_door_gives_the_token_and_names_the_service(monkeypatch):
    monkeypatch.setenv(InsideIgni.URL, DOOR)
    monkeypatch.setenv(InsideIgni.SECRET, 'door-secret')
    seen: list[httpx.Request] = []

    def both(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        if str(request.url) == DOOR:
            refresh = request.headers.get(InsideIgni.REFRESH) == '1'
            token = 'second' if refresh else 'first'
            return httpx.Response(200, json={'access_token': token, 'expires_in': 600, 'service_url': URL})
        if request.headers['Authorization'] == 'Bearer first':
            return httpx.Response(401, json={'detail': 'expired'})
        return httpx.Response(200, json={'people': []})

    http = httpx.AsyncClient(transport=httpx.MockTransport(both))
    client = DocChain(None, InsideIgni(http=http), http=http)
    await client.colleagues()

    door_calls = [r for r in seen if str(r.url) == DOOR]
    service_calls = [r for r in seen if str(r.url) != DOOR]
    assert {r.headers['Authorization'] for r in door_calls} == {'Bearer door-secret'}
    assert [r.headers.get(InsideIgni.REFRESH) for r in door_calls][-1] == '1'
    assert [r.url.path for r in service_calls] == ['/v1/colleagues'] * 2
    assert {r.url.host for r in service_calls} == {'docchain.test'}
    assert service_calls[-1].headers['Authorization'] == 'Bearer second'


async def test_outside_igni_it_says_so(monkeypatch):
    monkeypatch.delenv(InsideIgni.URL, raising=False)
    monkeypatch.delenv(InsideIgni.SECRET, raising=False)

    with pytest.raises(NotSignedIn, match='not inside igni'):
        await DocChain.inside_igni(URL).colleagues()
