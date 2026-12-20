"""igni DocChain, from your own code: every call, as a person, an app or one of its spaces."""

from igni_artifacts_client.client import DocChain
from igni_artifacts_client.consistency import Consistency
from igni_artifacts_client.errors import (
    Busy,
    Conflict,
    DocChainError,
    Invalid,
    NotAllowed,
    NotSignedIn,
    ServiceUnavailable,
)
from igni_artifacts_client.room import DocumentRoom
from igni_artifacts_client.webhooks import WebhookBatch, WebhookEvent, WebhookRejected, verify_webhook

__all__ = [
    'Consistency',
    'DocChain',
    'DocChainError',
    'Conflict',
    'DocumentRoom',
    'Invalid',
    'NotAllowed',
    'NotSignedIn',
    'Busy',
    'ServiceUnavailable',
    'verify_webhook',
    'WebhookBatch',
    'WebhookEvent',
    'WebhookRejected',
]
