# igni DocChain clients

Every call of [igni DocChain](https://igni.sh/docs/docchain) from your own code: as a person, as an app, or as one of an app's spaces. Both clients are generated from one description of DocChain's client API, [`openapi.json`](openapi.json).

| Language | Package | Install | Docs |
|---|---|---|---|
| Python | [`igni-doc-chain`](https://pypi.org/project/igni-doc-chain/) | `pip install igni-doc-chain` | [python/README.md](python/README.md) |
| TypeScript | [`@ignite-ember/doc-chain`](https://www.npmjs.com/package/@ignite-ember/doc-chain) | `npm install @ignite-ember/doc-chain` | [typescript/README.md](typescript/README.md) |

A client's version is the DocChain version it was generated from. Client `0.3.0` speaks to DocChain `0.3.0` and later.

```python
from doc_chain import DocChain
from doc_chain.models import GraphCypherQuery

async with DocChain.as_space(space, 'https://docchain.example.com') as doc_chain:
    found = await doc_chain.graph.search(q='MFA', project_id=vendor)
    proof = await doc_chain.chain.verify(found.hits[0].slug)
    rows = await doc_chain.graph.cypher(GraphCypherQuery(
        cypher='MATCH (d {kind: $k}) RETURN d.name',
        parameters={'k': 'finding'}))
```

## Reads you write yourself

Cypher (`graph.cypher`, `graph.cypher_many`), SQL (`sql.query`, `sql.query_many`) and saved queries (`graph.run_query`,
`graph.run_queries`) answer only what the caller may open, with no row cap. Each runs for **10 seconds** at most
unless it says otherwise, and the service stops it then and says so:

```python
doc_chain = DocChain.as_app(app, url, timeout=60)               # every read of this client: 60 s
await doc_chain.graph.cypher(GraphCypherQuery(cypher=q, timeout=2))     # this one: 2 s
await doc_chain.graph.cypher(GraphCypherQuery(cypher=q, timeout=None))  # this one: as long as it takes
```

The client waits a few seconds past a read's timeout; a service that gives no answer by then raises
`ServiceUnavailable`, never a wait for ever. Any other call waits 30 seconds.

A large answer can stream: `sql.query` always does, `graph.cypher_stream` is `graph.cypher` streamed. Each row comes
as it is read, as a dict of its columns, so a million rows never sit in memory at once:

```python
async for row in doc_chain.sql.query(SqlQuery(sql='SELECT title, state FROM bi.documents')):
    print(row['title'])
rows = await doc_chain.graph.cypher_stream(GraphCypherQuery(cypher=q)).all()   # or every row at once
```

In TypeScript: `{ timeout: 60 }` on the client, `timeout` on a read, `null` for none; `for await (const row of
docChain.sql.query({ sql }))`, and `docChain.graph.cypherStream(query).all()`.

Types and access rules, what a caller can see and why, and watches with webhooks: [docs/EXAMPLES.md](docs/EXAMPLES.md).

## How the clients are made

```mermaid
flowchart LR
  service["DocChain's routes"] -->|exported by DocChain| doc["openapi.json"]
  doc -->|tools/codegen.py| py["python/<br/>models.py, api.py"]
  doc -->|tools/codegen.py| ts["typescript/<br/>models.ts, api.ts"]
```

DocChain exports `openapi.json` with each release. A new version reaches this repository as a pull request that replaces the file and regenerates:

```sh
cp ../igni__docchain/clients/openapi.json openapi.json
make generate   # models and calls in both clients
make check      # fails while either is stale
make test       # lint, types, tests and builds, as a release does
```

Only `models.*` and `api.*` are generated; the rest of each client (tokens, errors, the room, the `DocChain` class) is written by hand. DocChain's own tests drive the published Python client against the service.

## Releasing

[docs/PUBLISHING.md](docs/PUBLISHING.md).

## Contributing

Every commit carries a `Signed-off-by:` line ([Developer Certificate of Origin](https://developercertificate.org/)): `git commit -s`. A pull request changing `models.*` or `api.*` by hand fails `make check`; change `openapi.json` in DocChain instead, or `tools/codegen.py` here.

## Licence

Apache-2.0 ([LICENSE](LICENSE)). DocChain itself is a paid igni module under its own licence.
