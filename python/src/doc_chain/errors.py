"""What the service said no with, by what the caller can do about it."""

from __future__ import annotations


class DocChainError(Exception):
    """The service refused a call; `status` and `detail` are its own."""

    def __init__(self, status: int, detail: str) -> None:
        super().__init__(f'{status}: {detail}')
        self.status = status
        self.detail = detail


class NotSignedIn(DocChainError):
    """401: the token was refused even after a fresh one."""


class NotAllowed(DocChainError):
    """403 or 404: no such document, or not one the caller may open; the service does not say which."""


class Conflict(DocChainError):
    """409: somebody wrote first, or the thing is taken; read again and retry."""


class Invalid(DocChainError):
    """400 or 422: the call itself is wrong."""


class ServiceUnavailable(DocChainError):
    """5xx: the service, or something it needs, cannot answer now."""


class Busy(DocChainError):
    """429: the graph is busy with queries over everything; `retry_after` seconds is a fair wait."""

    def __init__(self, status: int, detail: str, retry_after: float = 1.0) -> None:
        super().__init__(status, detail)
        self.retry_after = retry_after


def error_for(status: int, detail: str, retry_after: float = 1.0) -> DocChainError:
    """The error a status stands for."""
    if status == 429:
        return Busy(status, detail, retry_after)
    if status == 401:
        return NotSignedIn(status, detail)
    if status in (403, 404):
        return NotAllowed(status, detail)
    if status == 409:
        return Conflict(status, detail)
    if status in (400, 422):
        return Invalid(status, detail)
    if status >= 500:
        return ServiceUnavailable(status, detail)
    return DocChainError(status, detail)
