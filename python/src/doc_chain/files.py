"""A document's files: added, read and removed, kept in the organisation's own S3-compatible store.

    report = await doc_chain.files.add(document, Path('report.pdf'))
    await doc_chain.chain.append(document, AppendVersion(content=text, base_n=3, files=[report.id]))
    await doc_chain.files.save(document, report, Path('copy.pdf'))

A file is the document's from the version that names it; one no version names is removed after a day. A version's
`files` is every file it carries; left out, it carries those of the version before.
"""

from __future__ import annotations

import mimetypes
import os
from collections.abc import AsyncIterator, Awaitable, Callable
from pathlib import Path
from typing import Any
from urllib.parse import quote
from uuid import uuid4

import httpx

from doc_chain.api import FilesApi
from doc_chain.errors import error_for
from doc_chain.models import FileRow, NewFile
from doc_chain.refs import Ref, Slug, id_of, slug_of

#: Seconds without an answer after a file is sent: the service checks it and puts it in the store first.
SEND_TIMEOUT = 600.0
#: How much of a file is read from disk at a time.
CHUNK = 1024 * 1024


class Files(FilesApi):
    """`files`: a document's files, and the organisation's own store they are kept in."""

    def __init__(
        self, call: Callable[..., Any], send: Callable[..., Awaitable[httpx.Response]], http: httpx.AsyncClient
    ) -> None:
        super().__init__(call)
        self._send = send
        self._http = http

    async def add(
        self, slug: Slug, content: bytes | Path, *, name: str = '', content_type: str = '', about: str = ''
    ) -> FileRow:
        """`content` (bytes, or a file on disk) kept for the document, to name in a version's `files`.

        `name` is a file on disk's own unless given; bytes need one. `about`: the person it is about, by user id or
        email (a CV, an ID scan): erasing them removes it.
        """
        name = name or (content.name if isinstance(content, Path) else '')
        if not name:
            raise ValueError('a file given as bytes needs a name')
        size = content.stat().st_size if isinstance(content, Path) else len(content)
        kind = content_type or mimetypes.guess_type(name)[0] or 'application/octet-stream'
        announced = await self.announce(slug, NewFile(name=name, content_type=kind, size=size, about=about))
        return await self.send(slug, announced, content)

    async def send(self, slug: Slug, file_id: Ref, content: bytes | Path) -> FileRow:
        """The bytes of a file already announced (`announce`); `add` does both."""
        size = content.stat().st_size if isinstance(content, Path) else len(content)
        path = f'/v1/docchain/shared/{_segment(slug_of(slug))}/files/{_segment(id_of(file_id))}/content'
        answer = await self._send(
            'PUT',
            path,
            content=_OnDisk(content) if isinstance(content, Path) else content,
            headers={'Content-Type': 'application/octet-stream', 'Content-Length': str(size)},
            timeout=SEND_TIMEOUT,
        )
        return FileRow.model_validate(answer.json())

    async def read(self, slug: Slug, file_id: Ref) -> bytes:
        """The file's bytes, whole in memory; `save` writes a large one to disk."""
        return b''.join([piece async for piece in self._pieces(slug, file_id)])

    async def save(self, slug: Slug, file_id: Ref, to: Path) -> None:
        """The file written to `to`, which appears only once it is whole."""
        part = to.with_name(f'.{to.name}.{uuid4().hex}.part')
        try:
            with part.open('xb') as target:
                async for piece in self._pieces(slug, file_id):
                    target.write(piece)
            os.replace(part, to)
        finally:
            part.unlink(missing_ok=True)

    async def _pieces(self, slug: Slug, file_id: Ref) -> AsyncIterator[bytes]:
        # The link is the permission: no token goes with it.
        link = await self.link(slug, file_id)
        async with self._http.stream('GET', link.url) as answer:
            if answer.status_code >= 400:
                await answer.aread()
                raise error_for(answer.status_code, _detail(answer))
            async for piece in answer.aiter_bytes():
                yield piece


class _OnDisk:
    """A file's bytes, read from its start each time it is sent: a call refused for its token is sent again."""

    def __init__(self, path: Path) -> None:
        self._path = path

    async def __aiter__(self) -> AsyncIterator[bytes]:
        with self._path.open('rb') as source:
            while piece := source.read(CHUNK):
                yield piece


def _segment(value: str) -> str:
    return quote(value, safe='')


def _detail(answer: httpx.Response) -> str:
    try:
        return str(answer.json().get('detail', ''))
    except (ValueError, AttributeError):
        return answer.text[:500]
