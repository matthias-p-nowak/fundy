# Python package

- `code/fundy/__init__.py` — importing `fundy` starts the FastAPI/WebSocket server (via `uvicorn.Server`) in a background daemon thread, using the port from `code/config.yaml`.
- `code/fundy/config.py` — loads `port` from `code/config.yaml` (`../config.yaml` relative to the package), defaults to `8765` if the file is missing or the key is absent.
- `code/fundy/server.py` — FastAPI app:
  - `GET /health` — returns the server's start time (ISO 8601, UTC).
  - `WS /ws` — accepts scrappy/extension connections; currently logs received filename (text) and content (bytes) messages, no persistence/analysis yet.
  - On startup, prints the `/health` URL (`http://<hostname>:<port>/health`) to stdout.
- `code/config.yaml` — default config, `port: 8765`.
- `code/pyproject.toml` — package metadata, deps: `fastapi`, `uvicorn`, `pyyaml`.

# Deployment

- `justfile` `sync` target rsyncs `code/` to `me@xen:prj/fundy/`.
