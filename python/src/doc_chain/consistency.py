"""How a write reaches DocChain's graph, and how a read waits for it (DocChain's `docs/ACCESS_AT_READ_TIME.md`).

`strong` (the default): the write is in the graph before its answer comes back. `eventual`: the write is committed and
the graph follows a moment later, for bulk loads; its answer carries the change's number, and a read sent after it
waits for that change, so a client reads its own writes.
"""

from __future__ import annotations

from typing import Literal

Consistency = Literal['strong', 'eventual']

#: The headers it travels in.
ASK = 'X-DocChain-Consistency'
SEQ = 'X-DocChain-Seq'
AFTER = 'X-DocChain-After'


class Changes:
    """The newest change an eventual write of this client was given; shared by its views (`with_consistency`)."""

    def __init__(self) -> None:
        self.newest = 0

    def saw(self, seq: str | None) -> None:
        if seq and seq.strip().isdigit():
            self.newest = max(self.newest, int(seq))
