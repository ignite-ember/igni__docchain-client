"""An answer that streams: its columns, then each row as it comes, then how many there were."""

from __future__ import annotations

import json
from collections.abc import AsyncIterator, Callable
from contextlib import AbstractAsyncContextManager
from typing import Any

import httpx

from doc_chain.errors import error_for


class Lines:
    """A read's answer as it comes: iterate it for each row (a dict of its columns), or `await all()` for every row.

        async for row in doc_chain.sql.query(SqlQuery(sql='SELECT title FROM bi.documents')):
            print(row['title'])
        rows = await doc_chain.graph.cypher_stream(query).all()

    Nothing is asked until it is read, and it can be read once. After the last row, `count` says how many rows the
    read made and `truncated` whether `max_rows` cut them. A read that failed after rows had left raises once those
    rows are given.
    """

    def __init__(self, opened: Callable[[], AbstractAsyncContextManager[httpx.Response]]) -> None:
        self._opened = opened
        self._read = False
        #: The answer's columns, in order; known once the first line has come.
        self.columns: list[str] = []
        #: How many rows the read made; known once the last line has come.
        self.count: int | None = None
        #: Whether `max_rows` cut the answer.
        self.truncated = False

    async def __aiter__(self) -> AsyncIterator[dict[str, Any]]:
        if self._read:
            raise RuntimeError('an answer that streams is read once; ask again for another')
        self._read = True
        async with self._opened() as response:
            async for line in response.aiter_lines():
                if not line.strip():
                    continue
                value = json.loads(line)
                if isinstance(value, list):
                    yield dict(zip(self.columns, value, strict=True))
                elif 'columns' in value:
                    self.columns = list(value['columns'])
                else:
                    self.count = value.get('rows')
                    self.truncated = bool(value.get('truncated'))
                    if value.get('error'):
                        raise error_for(400, str(value['error']))

    async def all(self) -> list[dict[str, Any]]:
        """Every row, collected."""
        return [row async for row in self]
