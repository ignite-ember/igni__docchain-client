"""A token the caller supplies, from wherever it keeps one."""

from __future__ import annotations

import inspect
from collections.abc import Awaitable, Callable


class Supplied:
    """Calls `supply` for every token; it may be sync or async."""

    def __init__(self, supply: Callable[[], str | Awaitable[str]]) -> None:
        self._supply = supply

    async def token(self, *, fresh: bool = False) -> str:
        value = self._supply()
        return await value if inspect.isawaitable(value) else value
