# igni DocChain clients

Every call of [igni DocChain](https://igni.sh/docs/docchain) from your own code: as a person, as an app, or as one of an app's spaces. Both clients are generated from one description of DocChain's client API, [`openapi.json`](openapi.json).

| Language | Package | Install | Docs |
|---|---|---|---|
| Python | [`igni-artifacts-client`](https://pypi.org/project/igni-artifacts-client/) | `pip install igni-artifacts-client` | [python/README.md](python/README.md) |
| TypeScript | [`@ignite-ember/artifacts-client`](https://www.npmjs.com/package/@ignite-ember/artifacts-client) | `npm install @ignite-ember/artifacts-client` | [typescript/README.md](typescript/README.md) |

A client's version is the DocChain version it was generated from. Client `0.3.0` speaks to DocChain `0.3.0` and later.

```python
from igni_artifacts_client import DocChain
from igni_artifacts_client.models import GraphCypherQuery

async with DocChain.as_space(space, 'https://docchain.example.com') as doc_chain:
    found = await doc_chain.graph.search(q='MFA', project_id=vendor)
    proof = await doc_chain.chain.verify(found.hits[0].slug)
    rows = await doc_chain.graph.cypher(GraphCypherQuery(
        cypher='MATCH (d {kind: $k}) RETURN d.name',
        parameters={'k': 'finding'}))
```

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
