# @ignite-ember/doc-chain

Every call of igni DocChain from your own TypeScript or JavaScript code: as a person, as an app, or as one of an app's spaces.

```sh
npm install @ignite-ember/doc-chain
```

The client's version is the DocChain version it was generated from. Client `0.3.0` speaks to DocChain `0.3.0` and later.

## Who is calling

DocChain takes the token igni server gives an identity for DocChain's own URL. The client asks for one before each call and once more after a refused one.

| Caller | Constructor | Token from |
|---|---|---|
| An app, as itself | `DocChain.asApp(app, url)` | igni-client's `App.tokenFor(url)` |
| One of an app's spaces (an end user, with access of its own) | `DocChain.asSpace(space, url)` | igni-client's `Space.tokenFor(url)` |
| A person | `DocChain.asPerson(person, url)` | igni-client's `Person` or `ApiKey` `.tokenFor(url)` |
| Code running inside igni (an extension, a VM) | `DocChain.insideIgni()` | igni's loopback door (`IGNI_SERVICE_TOKEN_URL`, `IGNI_SERVICE_TOKEN_SECRET`); the URL is the one igni names |
| Anything else | `DocChain.withToken(url, supply)` | `supply()`, sync or async |

`asApp`, `asSpace` and `asPerson` take igni-client's objects (`npm install @ignite-ember/igni-client`), or anything with an async `tokenFor(audience)`.

```ts
import { App } from "@ignite-ember/igni-client";
import { DocChain } from "@ignite-ember/doc-chain";

const app = new App("app-review-bot", { server: "https://igni.acme.internal", keyFile: "app-key.pem" });
const docChain = DocChain.asApp(app, "https://docchain.example.com");
const projects = await docChain.findProjects();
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

```ts
const forAda = docChain.actingFor("u_ada"); // the same connection; every call says X-DocChain-Acting-For: u_ada
await forAda.chain.append(slug, { content: "…", base_n: 3 });
```

## The calls

One method per operation of the service, in camelCase, with its types exported from the package. Every operation is
described in [`openapi.json`](https://github.com/ignite-ember/igni__docchain-client/blob/main/openapi.json). They sit in three places:

**Pass the thing, not its id.** Wherever a request takes an id, it also takes what the service answered:
`type_id: risk`, `doc_chain.addGroupMember(committee, …)`, `doc_chain.watches.pause(watch)`, `notify: [committee, ana]`,
`slug: document`. The client sends the id, a group as `group:<id>`, a person by user id, an app as `app:<id>`, a
document by its slug; a string is sent as it is.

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
- `decideSource`, `sourceEvidence`, `sourceReview`, `keepSourceReview`, `repinSource`;
- `readDraft`, `saveDraft`, `dropDraft`, `publishDraft`;
- `setWriters`, `transfer`.

**`doc_chain.graph`: the documents graph**
- `cypher`: your own read-only Cypher, below;
- `search` (by meaning), `similar` (documents closest in meaning to one);
- `relations` (out, in or both, by type and depth), `path` (fewest relations between two documents);
- `projectRelations`, `projectLinks`;
- `decideRelation` (confirm or dismiss a proposed relation), `setRelationTypes`.

**`doc_chain.storage`** (an igni super admin's, for any organisation igni gives DocChain)
- `organisation`, `set` (connects, checks, keeps: DocChain is on), `remove` (DocChain is off; the graph is untouched);
- `replicas`, `addReplica`, `removeReplica`.

**`doc_chain`**
- `listDocuments`, `tree`, `createFolder`, `updateFolder`, `deleteFolder`, `placeDocument`, `projectDocuments`;
- `createProject`, `findProjects`, `readProject`, `projectStatus`, `setMetadataSchema`;
- `bindFolder`, `unbindFolder`, `resolveFolder`;
- `documentRoster`, `grantView`, `colleagues`, `organisationApps`, `mentionOptions`;
- `lockedDocument`, `askForAccess`, `waitingOn`, `settleAsk`;
- `postComment`, `listComments`, `replyToComment`, `resolveComment`, `syncComments`, `commentEvents`.

A version carries `metadata` and `relations` in `doc_chain.chain.append`. A relation names a type, a target document and an
optional `weight`: zero or more, up to 1,000,000,000. Search and project listings filter by metadata with
`meta=key:value`.

```ts
const found = await docChain.graph.search({ q: "rollback plan", project_id: project });
const slug = found.hits![0].slug;
await docChain.postComment(slug, { version: 1, body: "Is step 3 still right?" });
await docChain.chain.append(slug, { content: "...", base_n: 1, sources: { pins: [] } });
const report = await docChain.chain.verify(slug);
```

## Cypher

`doc_chain.graph.cypher` runs your own Cypher over the graph, with your own parameters. It only reads, and it reads only the
documents the caller may open: the service rewrites the query to that before it runs. Name a project to read one, or
leave it out to read every project the caller may see.

```ts
const answer = await docChain.graph.cypher({
  cypher:
    "MATCH (d:Document)-[:HAS_VERSION]->(v:Version {head: true}) " +
    "WHERE d.kind = $kind AND v.created_at >= $since " +
    "RETURN d.doc_id AS id, d.name AS name, v.n AS version",
  parameters: { kind: "policy", since: "2026-01-01" },
  max_rows: 5000,
});
for (const row of answer.rows ?? []) console.log(row.id, row.name, row.version);
```

- **The graph:** `(:Document {doc_id, name, kind, ...})-[:HAS_VERSION]->(:Version {n, head, content, ...})-[:HAS_CHUNK]->(:Chunk)`;
  a version's sources are `(:Version)-[:DERIVED_FROM {state, pinned_n}]->(:Version)`, metadata
  `(:Document)-[:HAS_META]->(:Meta {key, value})`, relations `(:Document)-[:RELATES {type, weight}]->(:Document)`.
- **Parameters** are JSON values: strings, numbers, booleans, null, arrays and objects. Names are letters, digits and
  `_`; names beginning `__igni` are the service's own.
- **`semantic_query`** binds its text as `$semantic_query` and its embedding as `$query_vector`, for
  `vector.similarity.cosine(c.embedding, $query_vector)`.
- **Rows:** up to `max_rows` (1,000 by default, 10,000 at most), with whole values; `truncated` says more matched.
  A query runs for 30 seconds at most.
- **Refused:** writes, procedure calls, `LOAD CSV`, more than one statement, and a parameter the query uses but you did
  not pass. Each is `Invalid` with the reason.

**A dashboard asks its queries together.** `doc_chain.graph.cypherMany` runs up to 20 queries as one: what you may see is
worked out once and every query is answered from it, so ten widgets cost one query over everything, not ten. Each
answer is what `doc_chain.graph.cypher` gives for that query alone; one refused says why in its own `error`, and the others
still run. In a batch, name every column (`RETURN a.name AS name`), and drop repeats with `DISTINCT` rather than a
`UNION` (`UNION ALL` is fine).

```ts
const { answers } = await docChain.graph.cypherMany({
  project_id: project,
  queries: [
    { cypher: "MATCH (r:Risk) RETURN r.state AS state, count(*) AS n" },
    { cypher: "MATCH (r:Risk) WHERE r.f_impact >= $least RETURN r.name AS name", parameters: { least: 4 } },
  ],
});
```

**A page asks its SQL together.** `docChain.sql.queryMany` runs up to 20 SQL statements as one read: one request,
one transaction and one lease, each statement answered whole as `docChain.sql.query` answers it alone. One refused, or
one Postgres refuses, says why in its own `error`, and the others still run.

```ts
const { answers } = await docChain.sql.queryMany({
  project_id: project,
  queries: [
    { sql: "SELECT state, count(*) AS n FROM risks GROUP BY state" },
    { sql: "SELECT title FROM risks WHERE impact >= :least", parameters: { least: 4 } },
  ],
});
```

**Busy.** Queries over everything a reader may see are bounded per graph server; a busy one is answered 429. The
client waits as told (`Retry-After`) and asks again a few times, then throws `Busy`, whose `retryAfter` says how long
to wait. The labels and properties a query may name, and keep naming, are DocChain's `docs/CYPHER_CONTRACT.md`.

## Consistency

A write is **strong** unless asked otherwise: it is in DocChain's graph, and so decides every read, before its answer
comes back. A bulk load can be **eventual**: the data is committed at once and the graph follows a moment later.

```ts
const docChain = DocChain.asApp(app, url);                // strong: the default
const bulk = docChain.withConsistency("eventual");        // the same client, its writes eventual
for (const page of pages) await bulk.chain.start(page);
const found = await docChain.projectDocuments(project); // waits until the load is in the graph
```

An eventual write's answer names its change (`doc_chain.lastChange`); the client's reads wait for the newest one it was
given, so it reads its own writes, and come back a few times while the graph catches up. `{ consistency: "eventual" }`
makes every write eventual; `{ readsWait: false }` lets reads go without waiting.

## Bulk

Up to 1,000 documents in one request, and one change: each item is checked and recorded exactly as it would be on its
own, the graph is written once for them all, and an item refused refuses the request (named by its place,
`Item 2 (pricing): …`) with nothing of it kept.

```ts
const done = await docChain.bulkDocuments(project, {
  documents: [
    { doc_id: "pricing", title: "Pricing", content: "# Pricing\n…", writers: ["cy@acme.test"] },
    { doc_id: "roadmap", title: "Roadmap", type: "Plan", content: "…", metadata: { quarter: "Q1" } },
  ],
});
await docChain.bulkVersions({ versions: done.documents.map((d) => ({ slug: d.slug, base_n: d.n, content: "Next." })) });
```

`doc_chain.bulkAccess` adds readers and sets writers, `doc_chain.bulkDelete` deletes; both their owner's only, as one by one.

## Files

A document can carry files. They are kept in the organisation's own S3-compatible store, which an admin connects
once (`files.connectStore`, or DocChain's own site).

```ts
const report = await docChain.files.add(slug, file); // a File; for a Blob or bytes: { name: "report.pdf" }
await docChain.chain.append(slug, { content, base_n: 3, files: [report.id] });

const answer = await docChain.files.read(slug, report); // a Response: .blob(), .arrayBuffer() or .body
```

A file becomes the document's with the version that names it; one that no version names is removed after a day.
A version's `files` is every file it carries; left out, it carries those of the version before. Its hash covers each
file's SHA-256, so the history proves which file it rested on. To fill a `link` field: `metadata: { evidence: { file: report.id } }`.

`about: "cy@acme.test"` on `add` says whom a file is about: erasing that person removes it. Reading checks access
each time. With no store connected, adding throws `Conflict`; with the store away, `ServiceUnavailable`.

Also: `files.list`, `link` (a link for somebody's browser, for 60 seconds), and for an admin `store`,
`disconnectStore`, `known` (files by who added them or whom they are about), `remove` (for good).

## When the service says no

Each refusal is a `DocChainError` with the service's `status` and `detail`:

| Error | Status | Meaning |
|---|---|---|
| `NotSignedIn` | 401 | The token was refused even after a fresh one. |
| `NotAllowed` | 403, 404 | No such document, or not one the caller may open. The service doesn't say which. |
| `Conflict` | 409 | Somebody wrote first; read again. |
| `Invalid` | 400, 422 | The call itself is wrong. |
| `Busy` | 429 | The graph is busy with queries over everything; wait `retryAfter` seconds. |
| `ServiceUnavailable` | 5xx | The service, or something it needs, can't answer now. |

## The comment stream

```ts
for await (const cursor of docChain.commentEvents(last)) {
  const changes = await docChain.syncComments({ since: cursor });
}
```

The document room is a WebSocket described in `openapi.json` (`x-igni-websockets`); send `{"token": "..."}` as its first frame.

## Licence

Apache-2.0.
