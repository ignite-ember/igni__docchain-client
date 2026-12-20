"""What the client asks for a token before each call."""

from __future__ import annotations

from typing import Protocol


class TokenSource(Protocol):
    """A token for DocChain; `fresh` asks for one other than a refused one."""

    async def token(self, *, fresh: bool = False) -> str: ...
