"""A document's room: who is in it, and its live edits, over the service's WebSocket.

The token goes in the first frame, never on the URL. Frames are JSON; the
shapes are `HelloFrame`, `RosterFrame`, `DraftFrame`, `UpdateFrame` and
`SnapshotRequest` from the service, and `RoomMessage` from the client.
"""

from __future__ import annotations

import json
from collections.abc import AsyncIterator
from typing import Any


class DocumentRoom:
    """One joined room; iterate it for the service's frames, `send` to edit."""

    def __init__(self, socket: Any) -> None:
        self._socket = socket

    @classmethod
    async def join(cls, url: str, token: str) -> DocumentRoom:
        try:
            from websockets.asyncio.client import connect
        except ImportError as exc:  # pragma: no cover - the extra is the fix
            raise ImportError('the room needs the extra: pip install "igni-artifacts-client[room]"') from exc
        socket = await connect(url)
        await socket.send(json.dumps({'token': token}))
        return cls(socket)

    async def send(self, frame: dict[str, Any]) -> None:
        """One frame to the room: an `edit`, a `cursor`, a `draft` or `editing`."""
        await self._socket.send(json.dumps(frame))

    async def frames(self) -> AsyncIterator[dict[str, Any]]:
        """The service's frames, until the room closes."""
        async for message in self._socket:
            yield json.loads(message)

    async def close(self) -> None:
        await self._socket.close()
