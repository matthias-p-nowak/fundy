# Accepted Requirements

- fundy has a companion project `scrappy`, located at `../scrappy`.
- The FastAPI WebSocket server auto-starts on `import fundy` (no explicit start call required).
- The server's listen port is configured via a YAML config file.
- A `health` endpoint reports the running server's start time.
- The Python package lives in `fundy/code`, synced to the remote server (`me@xen:prj/fundy`) via `rsync`, through a `justfile` target.
