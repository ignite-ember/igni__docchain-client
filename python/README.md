# igni-doc-chain

Every call of igni DocChain from your own Python code: as a person, as an app, or as one of an app's spaces.

```sh
pip install igni-doc-chain            # the calls
pip install "igni-doc-chain[room]"    # and a document's live room
```

The client's version is the DocChain version it was generated from. Client `0.3.0` speaks to DocChain `0.3.0` and later.

## Who is calling

DocChain takes the token igni server gives an identity for DocChain's own URL. The client asks for one before each call and once more after a refused one.

| Caller | Constructor | Token from |
|---|---|---|
| An app, as itself | `DocChain.as_app(app, url)` | igni-client's `App.token_for(url)` |
| One of an app's spaces (an end user, with access of its own) | `DocChain.as_space(space, url)` | igni-client's `Space.token_for(url)` |
| A person | `DocChain.as_person(person, url)` | igni-client's `Person` or `ApiKey` `.token_for(url)` |
| Code running inside igni (an extension, a VM) | `DocChain.inside_igni()` | igni's loopback door (`IGNI_SERVICE_TOKEN_URL`, `IGNI_SERVICE_TOKEN_SECRET`); the URL is the one igni names |
| Anything else | `DocChain.with_token(url, supply)` | `supply()`, sync or async |

`as_app`, `as_space` and `as_person` take igni-client's objects (`pip install igni-client`), or anything with an async `token_for(audience)`.

```python
from igni_client import App
from doc_chain import DocChain

app = App('app-review-bot', server='https://igni.acme.internal', key_file='app-key.pem')
async with DocChain.as_app(app, 'https://docchain.example.com') as doc_chain:
    projects = await doc_chain.find_projects()
```

An organisation admin switches DocChain on for the app in igni's portal. An app opens:
- public documents;
- its own;
- a document shared with the whole organisation (`organisation` visibility): people and apps alike;
- a private document only once its owner names the app (`app:<app id>`) in the share dialog, as they would name a colleague.

An app never opens a document shared with an email domain, nor anything in another organisation.

**Acting for somebody.** An app carrying out one of its people's requests says whom it acts for, and DocChain records
them beside the app, in the hash, on each version and decision it writes. It is the app's word: it changes nothing the
app may do. Only an app may say it.

```python
for_ada = doc_chain.acting_for('u_ada')        # the same connection; every call says X-DocChain-Acting-For: u_ada
await for_ada.chain.append(slug, AppendVersion(content='…', base_n=3))
```

## The calls

One async method per operation of the service, with its models in `doc_chain.models`. Every operation is
described in [`openapi.json`](https://github.com/ignite-ember/igni__docchain-client/blob/main/openapi.json). They sit in three places:

**Pass the thing, not its id.** Wherever a request takes an id, it also takes what the service answered:
`type_id=risk`, `doc_chain.add_group_member(committee, …)`, `doc_chain.watches.pause(watch)`, `notify=[committee, ana]`,
`slug=document`. The client sends the id (a project's `project_id`), a group as `group:<id>`, a person by user id, an
app as `app:<id>`, a document by its slug; a string is sent as it is.

- **`doc_chain.chain`**: one document's chain, its versions and what they were built on;
- **`doc_chain.graph`**: the documents graph, across documents;
- **`doc_chain.files`**: a document's files, in the organisation's own store;
- **`doc_chain.storage`**: an organisation's graph and its replicas, for an igni super admin;
- **`doc_chain`** itself: documents, folders, projects, sharing and comments.

**`doc_chain.chain`: a document's chain**
- `start` (publish a document: version 1), `append`, `read` (every version), `version`, `page`, `delete`;
- `verify`: check the version history against its hash chain;
- `lineage`, `passages`;
- `staleness` (the out-of-date tree a document is in), `stale` (your documents standing on something that moved);
- `hold`, `release`, `holds`;
- `decide_source`, `source_evidence`, `source_review`, `keep_source_review`, `repin_source`;
- `read_draft`, `save_draft`, `drop_draft`, `publish_draft`;
- `set_writers`, `transfer`.

**`doc_chain.graph`: the documents graph**
- `cypher`: your own read-only Cypher, below;
- `search` (by meaning), `similar` (documents closest in meaning to one);
- `relations` (out, in or both, by type and depth), `path` (fewest relations between two documents);
- `project_relations`, `project_links`;
- `decide_relation` (confirm or dismiss a proposed relation), `set_relation_types`.

**`doc_chain.storage`** (an igni super admin's, for any organisation igni gives DocChain)
- `organisation`, `set` (connects, checks, keeps: DocChain is on), `remove` (DocChain is off; the graph is untouched);
- `replicas`, `add_replica`, `remove_replica`.

**`doc_chain`**
- `list_documents`, `tree`, `create_folder`, `update_folder`, `delete_folder`, `place_document`, `project_documents`;
- `create_project`, `find_projects`, `read_project`, `project_status`, `set_metadata_schema`;
- `bind_folder`, `unbind_folder`, `resolve_folder`;
- `document_roster`, `grant_view`, `colleagues`, `organisation_apps`, `mention_options`;
- `locked_document`, `ask_for_access`, `waiting_on`, `settle_ask`;
- `post_comment`, `list_comments`, `reply_to_comment`, `resolve_comment`, `sync_comments`, `comment_events`, `room`.

A version carries `metadata` and `relations` in `doc_chain.chain.append`. A relation names a type, a target document and an
optional `weight`: zero or more, up to 1,000,000,000. Search and project listings filter by metadata with
`meta=key:value`.

```python
from doc_chain.models import AppendVersion, PostComment

found = await doc_chain.graph.search(q='rollback plan', project_id=project)
slug = found.hits[0].slug
await doc_chain.post_comment(slug, PostComment(version=1, body='Is step 3 still right?'))
await doc_chain.chain.append(slug, AppendVersion(content='...', base_n=1, sources={'pins': []}))
assert (await doc_chain.chain.verify(slug)).ok
```

## Cypher

`doc_chain.graph.cypher` runs your own Cypher over the graph, with your own parameters. It only reads, and it reads only the
documents the caller may open: the service rewrites the query to that before it runs. Name a project to read one, or
leave it out to read every project the caller may see.

```python
from doc_chain.models import GraphCypherQuery

answer = await doc_chain.graph.cypher(
    GraphCypherQuery(
        cypher=(
            'MATCH (d:Document)-[:HAS_VERSION]->(v:Version {head: true}) '
            'WHERE d.kind = $kind AND v.created_at >= $since '
            'RETURN d.doc_id AS id, d.name AS name, v.n AS version'
        ),
        parameters={'kind': 'policy', 'since': '2026-01-01'},
        max_rows=5000,
    )
)
for row in answer.rows:
    print(row['id'], row['name'], row['version'])
```

- **The graph:** `(:Document {doc_id, name, kind, ...})-[:HAS_VERSION]->(:Version {n, head, content, ...})-[:HAS_CHUNK]->(:Chunk)`;
  a version's sources are `(:Version)-[:DERIVED_FROM {state, pinned_n}]->(:Version)`, metadata
  `(:Document)-[:HAS_META]->(:Meta {key, value})`, relations `(:Document)-[:RELATES {type, weight}]->(:Document)`.
- **Parameters** are JSON values: strings, numbers, booleans, null, lists and objects. Names are letters, digits and
  `_`; names beginning `__igni` are the service's own.
- **`semantic_query`** binds its text as `$semantic_query` and its embedding as `$query_vector`, for
  `vector.similarity.cosine(c.embedding, $query_vector)`.
- **Rows:** up to `max_rows` (1,000 by default, 10,000 at most), with whole values; `truncated` says more matched.
  A query runs for 30 seconds at most.
- **Refused:** writes, procedure calls, `LOAD CSV`, more than one statement, and a parameter the query uses but you did
  not pass. Each is `Invalid` with the reason.

**A dashboard asks its queries together.** `doc_chain.graph.cypher_many` runs up to 20 queries as one: what you may see is
worked out once and every query is answered from it, so ten widgets cost one query over everything, not ten. Each
answer is what `doc_chain.graph.cypher` gives for that query alone; one refused says why in its own `error`, and the others
still run. In a batch, name every column (`RETURN a.name AS name`), and drop repeats with `DISTINCT` rather than a
`UNION` (`UNION ALL` is fine).

```python
from doc_chain.models import BatchedQuery, GraphCypherBatch

answers = await doc_chain.graph.cypher_many(GraphCypherBatch(project_id=project, queries=[
    BatchedQuery(cypher='MATCH (r:Risk) RETURN r.state AS state, count(*) AS n'),
    BatchedQuery(cypher='MATCH (r:Risk) WHERE r.f_impact >= $least RETURN r.name AS name', parameters={'least': 4}),
]))
```

**A page asks its SQL together.** `doc_chain.sql.query_many` runs up to 20 SQL statements as one read: one request,
one transaction and one lease, each statement answered whole as `doc_chain.sql.query` answers it alone. One refused, or
one Postgres refuses, says why in its own `error`, and the others still run.

```python
from doc_chain.models import BatchedSql, SqlBatch

answers = await doc_chain.sql.query_many(SqlBatch(project_id=project, queries=[
    BatchedSql(sql='SELECT state, count(*) AS n FROM risks GROUP BY state'),
    BatchedSql(sql='SELECT title FROM risks WHERE impact >= :least', parameters={'least': 4}),
]))
```

**Busy.** Queries over everything a reader may see are bounded per graph server; a busy one is answered 429. The
client waits as told (`Retry-After`) and asks again a few times, then raises `Busy`, whose `retry_after` says how long
to wait. The labels and properties a query may name, and keep naming, are DocChain's `docs/CYPHER_CONTRACT.md`.

## Consistency

A write is **strong** unless asked otherwise: it is in DocChain's graph, and so decides every read, before its answer
comes back. A load can be **eventual**: the data is committed at once and the graph follows a moment later.

```python
doc_chain = DocChain.as_app(app, url)                     # strong: the default
bulk = doc_chain.with_consistency('eventual')             # the same client, its writes eventual
for page in pages:
    await bulk.chain.start(page)
found = await doc_chain.project_documents(project)        # waits until the load is in the graph
```

An eventual write's answer names its change (`doc_chain.last_change`); the client's reads wait for the newest one it was
given, so it reads its own writes, and come back a few times while the graph catches up. `DocChain(..., consistency=
'eventual')` makes every write eventual; `reads_wait=False` lets reads go without waiting.

## Bulk

Up to 1,000 documents in one request, and one change: each item is checked and recorded exactly as it would be on its
own, the graph is written once for them all, and an item refused refuses the request (named by its place,
`Item 2 (pricing): …`) with nothing of it kept.

```python
from doc_chain.models import BulkDocument, BulkDocuments, BulkVersion, BulkVersions

done = await doc_chain.bulk_documents(project, BulkDocuments(documents=[
    BulkDocument(doc_id='pricing', title='Pricing', content='# Pricing\n…', writers=['cy@acme.test']),
    BulkDocument(doc_id='roadmap', title='Roadmap', type='Plan', content='…', metadata={'quarter': 'Q1'}),
]))
await doc_chain.bulk_versions(BulkVersions(versions=[
    BulkVersion(slug=d.slug, base_n=d.n, content='Next.') for d in done.documents
]))
```

`doc_chain.bulk_access` adds readers and sets writers, `doc_chain.bulk_delete` deletes; both their owner's only, as one by one.

## Files

A document can carry files. They are kept in the organisation's own S3-compatible store, which an admin connects
once (`files.connect_store`, or DocChain's own site).

```python
from pathlib import Path
from doc_chain.models import AppendVersion

report = await doc_chain.files.add(slug, Path('report.pdf'))
await doc_chain.chain.append(slug, AppendVersion(content=text, base_n=3, files=[report.id]))

await doc_chain.files.save(slug, report, Path('copy.pdf'))     # or `files.read(slug, report)`, its bytes
```

A file becomes the document's with the version that names it; one that no version names is removed after a day.
A version's `files` is every file it carries; left out, it carries those of the version before. Its hash covers each
file's SHA-256, so the history proves which file it rested on. To fill a `link` field: `metadata={'evidence': {'file': report.id}}`.

`about='cy@acme.test'` on `add` says whom a file is about: erasing that person removes it. Reading checks access
each time. With no store connected, adding raises `Conflict`; with the store away, `ServiceUnavailable`.

Also: `files.list`, `link` (a link for somebody's browser, for 60 seconds), and for an admin `store`,
`disconnect_store`, `known` (files by who added them or whom they are about), `remove` (for good).

## When the service says no

Each refusal is a `DocChainError` with the service's `status` and `detail`:

| Error | Status | Meaning |
|---|---|---|
| `NotSignedIn` | 401 | The token was refused even after a fresh one. |
| `NotAllowed` | 403, 404 | No such document, or not one the caller may open. The service doesn't say which. |
| `Conflict` | 409 | Somebody wrote first; read again. |
| `Invalid` | 400, 422 | The call itself is wrong. |
| `Busy` | 429 | The graph is busy with queries over everything; wait `retry_after` seconds. |
| `ServiceUnavailable` | 5xx | The service, or something it needs, can't answer now. |

## The comment stream and the room

```python
async for cursor in doc_chain.comment_events(since=last):
    changes = await doc_chain.sync_comments(since=cursor)

room = await doc_chain.room(slug)          # needs the [room] extra
async for frame in room.frames():          # hello, roster, draft, edit, cursor, snapshot
    ...
```

## Licence

Apache-2.0.
