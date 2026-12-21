"""Every operation `openapi.json` describes is a call, on the client or in its `chain`, `graph`, `watches`,
`bi` and `storage` namespaces; the two streams are followed by hand (`comment_events`, `follow_watches`)."""

from __future__ import annotations

import json
from pathlib import Path

from doc_chain.api import BiApi, ChainApi, DocChainApi, GraphApi, StorageApi, WatchesApi

DOCUMENT = Path(__file__).resolve().parents[2] / 'openapi.json'


def _calls(api: type) -> set[str]:
    return {name for name, value in vars(api).items() if callable(value) and not name.startswith('_')}


def test_every_operation_but_the_stream_is_a_call() -> None:
    described = json.loads(DOCUMENT.read_text())
    names = {operation['operationId'] for item in described['paths'].values() for operation in item.values()}
    calls = (
        _calls(DocChainApi)
        | {f'chain_{name}' for name in _calls(ChainApi)}
        | {f'graph_{name}' for name in _calls(GraphApi)}
        | {f'watches_{name}' for name in _calls(WatchesApi)}
        | {f'bi_{name}' for name in _calls(BiApi)}
        | {f'storage_{name}' for name in _calls(StorageApi)}
    )

    assert calls == names - {'stream_comments', 'watches_stream'}


def test_chain_and_graph_operations_are_their_namespaces() -> None:
    """`chain_verify` is `doc_chain.chain.verify`, and nothing named for a namespace is left on the client itself."""
    namespaced = ('chain_', 'graph_', 'watches_', 'bi_', 'storage_')
    assert {name for name in _calls(DocChainApi) if name.startswith(namespaced)} == set()
    assert {'start', 'append', 'read', 'verify', 'lineage', 'staleness', 'stale'} <= _calls(ChainApi)
    assert {'cypher', 'search', 'similar', 'relations', 'path'} <= _calls(GraphApi)
    assert {
        'create',
        'list',
        'get',
        'update',
        'delete',
        'pause',
        'resume',
        'events',
        'set_webhook',
        'remove_webhook',
        'recipients',
        'settings',
        'set_settings',
    } == _calls(WatchesApi)
