.PHONY: generate check test

# The calls and models in both clients, from openapi.json.
generate:
	python3 tools/codegen.py

# Fails while either client is not what openapi.json makes.
check:
	python3 tools/codegen.py --check

# Both clients linted, typed, tested and built, as release.yml publishes them.
test:
	cd python && env -u UV_NO_SYNC uv run ruff check src tests && \
		env -u UV_NO_SYNC uv run ruff format --check src tests && \
		env -u UV_NO_SYNC uv run mypy && env -u UV_NO_SYNC uv run pytest -q
	cd typescript && npm ci --no-audit --no-fund && npm run typecheck && npm test && npm run build
