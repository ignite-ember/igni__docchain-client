"""A webhook's signature: taken when it is DocChain's, under your secret, and fresh; refused otherwise."""

from __future__ import annotations

import hashlib
import hmac
import json

import pytest

from igni_artifacts_client import WebhookRejected, verify_webhook

SECRET = 'a-secret'
BODY = json.dumps(
    {
        'watch_id': 'w-1',
        'watch_name': 'High and open',
        'gap': False,
        'events': [
            {
                'seq': 7,
                'at': '2026-12-20T09:14:03Z',
                'event': 'entering',
                'document_id': 'd-1',
                'slug': 's-1',
                'n': 2,
                'recipients': [{'user_id': 'u-1', 'email': 'cy@acme.test'}],
                'recipients_more': False,
            }
        ],
    }
).encode()


def _signed(body: bytes = BODY, *, at: int = 1_000_000, secret: str = SECRET) -> str:
    return f't={at},v1={hmac.new(secret.encode(), f"{at}.".encode() + body, hashlib.sha256).hexdigest()}'


def test_a_call_signed_with_your_secret_is_read():
    batch = verify_webhook(BODY, _signed(), SECRET, now=1_000_010)

    assert [(e.seq, e.slug, e.recipients[0].email) for e in batch.events] == [(7, 's-1', 'cy@acme.test')]


@pytest.mark.parametrize(
    ('body', 'signature', 'now'),
    [
        (BODY, _signed(secret='another'), 1_000_010),
        (BODY.replace(b'd-1', b'd-2'), _signed(), 1_000_010),
        (BODY, _signed(), 1_000_000 + 301),
        (BODY, 'v1=abc', 1_000_010),
        (BODY, '', 1_000_010),
    ],
    ids=['another secret', 'changed body', 'too old', 'no time', 'no signature'],
)
def test_anything_else_is_refused(body, signature, now):
    with pytest.raises(WebhookRejected):
        verify_webhook(body, signature, SECRET, now=now)
