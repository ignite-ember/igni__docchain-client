# Publishing the clients

| Registry | Package |
|---|---|
| PyPI | `igni-artifacts-client` |
| npmjs | `@ignite-ember/artifacts-client` |

Both carry the version of the DocChain service they were generated from, which is `info.version` in `openapi.json`.

## Releasing

1. `openapi.json`, `python/pyproject.toml` and `typescript/package.json` all name the same version.
2. Rehearse (optional): Actions → Release → Run workflow. The Python package goes to TestPyPI and the npm package is published as a dry run.
3. Release: push a tag `v<version>`, for example `git tag -s v0.3.0 -m "DocChain clients 0.3.0" && git push origin v0.3.0`.

The release attaches the wheel, sdist, npm tarball, a CycloneDX SBOM, `SHA256SUMS` and a GitHub build-provenance bundle to the GitHub Release. The npm package carries npm provenance, and PyPI gets the publish action's own attestations.

## One-time setup (owner)

The workflow stores no publishing credential. The registries trust it through trusted publishing, which needs this setup once.

1. **GitHub environments.** Create `pypi`, `testpypi` and `npm`. Give `pypi` and `npm` the same required reviewer, so one approval releases both, and let them deploy only from `v*` tags.
2. **PyPI.** At pypi.org → Your account → Publishing, add a pending publisher:
   - project `igni-artifacts-client`;
   - owner `ignite-ember`;
   - repository `igni__docchain-client`;
   - workflow `release.yml`;
   - environment `pypi`.

   Do the same on test.pypi.org, with environment `testpypi`, to rehearse.
3. **npmjs.** npm configures trusted publishing only on a package that exists.
   - For the first release, put a short-lived automation token for the `ignite-ember` org in the `npm` environment as `NPM_TOKEN`.
   - After that release, on the package's page → Settings → Trusted publishing, add GitHub Actions with repository `ignite-ember/igni__docchain-client`, workflow `release.yml` and environment `npm`.
   - Then delete `NPM_TOKEN`.
