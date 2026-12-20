"""A watch's webhook, as your endpoint receives it: check its signature, then read its events."""

from __future__ import annotations

import hashlib
import hmac
import time
from datetime import datetime

from pydantic import BaseModel, ConfigDict

from igni_artifacts_client.models import Recipient

#: How old a signed call may be, in seconds, before it is taken for a replay.
TOLERANCE = 300


class WebhookRejected(ValueError):
    """The call was not signed with your secret, or was signed too long ago."""


class WebhookEvent(BaseModel):
    """One event: ids, and the people it tells now. Read the document by its `slug`, as you may."""

    model_config = ConfigDict(extra='allow')

    seq: int
    at: datetime
    event: str
    document_id: str
    slug: str
    n: int | None = None
    recipients: list[Recipient]
    #: More people than `recipients` lists: page on with `doc_chain.watches.recipients(watch_id, seq, after=…)`.
    recipients_more: bool


class WebhookBatch(BaseModel):
    """What one call carries. The `Idempotency-Key` header names it: a repeat of a batch you took is the same."""

    model_config = ConfigDict(extra='allow')

    watch_id: str
    watch_name: str
    #: Events older than these were dropped with the replay window before they could be sent.
    gap: bool
    events: list[WebhookEvent]


def verify_webhook(
    body: bytes, signature: str, secret: str, *, tolerance: int = TOLERANCE, now: float | None = None
) -> WebhookBatch:
    """The batch, when `body` was signed with `secret` within `tolerance` seconds; `signature` is the
    `X-DocChain-Signature` header. Raises `WebhookRejected` otherwise."""
    parts = dict(part.split('=', 1) for part in signature.split(',') if '=' in part)
    stamp, given = parts.get('t', ''), parts.get('v1', '')
    if not stamp.isdigit() or not given:
        raise WebhookRejected('The call carries no DocChain signature.')
    if abs((now if now is not None else time.time()) - int(stamp)) > tolerance:
        raise WebhookRejected('The call was signed too long ago.')
    expected = hmac.new(secret.encode(), stamp.encode() + b'.' + body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(given, expected):
        raise WebhookRejected('The call was not signed with your secret.')
    return WebhookBatch.model_validate_json(body)
