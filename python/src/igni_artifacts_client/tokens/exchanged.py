"""A person's, an app's or a space's token for DocChain, exchanged at igni server by igni-client."""

from __future__ import annotations

from typing import Protocol


class ExchangesTokens(Protocol):
    """igni-client's `Person`, `ApiKey`, `App` or `Space`: anything with `token_for(audience)`."""

    async def token_for(self, audience: str) -> str: ...


class Exchanged:
    """The identity's token for DocChain's URL; igni-client keeps and renews it."""

    def __init__(self, identity: ExchangesTokens, audience: str) -> None:
        self._identity = identity
        self._audience = audience

    async def token(self, *, fresh: bool = False) -> str:
        return await self._identity.token_for(self._audience)
