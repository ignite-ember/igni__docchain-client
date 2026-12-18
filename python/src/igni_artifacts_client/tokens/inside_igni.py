"""The token igni hands an extension or a VM for DocChain, on its loopback door."""

from __future__ import annotations

import os
import time

import httpx
from pydantic import BaseModel

from igni_artifacts_client.errors import NotSignedIn


class _Issued(BaseModel):
    access_token: str
    expires_in: float = 600
    service_url: str = ''


class InsideIgni:
    """Asks `IGNI_SERVICE_TOKEN_URL` with `IGNI_SERVICE_TOKEN_SECRET`; kept until a minute before it expires."""

    URL = 'IGNI_SERVICE_TOKEN_URL'
    SECRET = 'IGNI_SERVICE_TOKEN_SECRET'
    #: Asks for a token other than the one the door holds, which the service refused.
    REFRESH = 'X-Igni-Token-Refresh'

    def __init__(self, *, http: httpx.AsyncClient | None = None) -> None:
        self._url = os.environ.get(self.URL, '')
        self._secret = os.environ.get(self.SECRET, '')
        self._http = http
        self._held: _Issued | None = None
        self._until = 0.0

    async def token(self, *, fresh: bool = False) -> str:
        if fresh or self._held is None or time.monotonic() >= self._until:
            await self._fetch(fresh)
        assert self._held is not None
        return self._held.access_token

    async def service_url(self) -> str:
        """DocChain's URL, as the door names it."""
        if self._held is None:
            await self._fetch(False)
        assert self._held is not None
        return self._held.service_url

    async def _fetch(self, fresh: bool) -> None:
        if not self._url or not self._secret:
            raise NotSignedIn(401, f'not inside igni: {self.URL} and {self.SECRET} are not set')
        headers = {'Authorization': f'Bearer {self._secret}'}
        if fresh:
            headers[self.REFRESH] = '1'
        http = self._http or httpx.AsyncClient(timeout=30)
        try:
            response = await http.get(self._url, headers=headers)
        finally:
            if self._http is None:
                await http.aclose()
        if response.status_code != 200:
            raise NotSignedIn(response.status_code, f'igni gave no token: {response.text[:200]}')
        self._held = _Issued.model_validate(response.json())
        self._until = time.monotonic() + max(self._held.expires_in - 60, 0)
