# Purpose
fundy is the remote analysis side for the scrappy DOM-capture browser extension: it receives data over WebSocket and analyzes it.

# Companion projects
- `scrappy` — browser extension + Go directory-watcher, located at `../scrappy`. Connects to fundy over WebSocket.

# WebSocket server
- Implemented with FastAPI, serving the WebSocket URL that scrappy (and the extension) connect to.
- Used from Jupyter, in Python.
- Server auto-starts as a side effect of importing the fundy library.
- Listen port is configurable via a YAML config file (`port` key).
- `health` endpoint reports the running server's start time.

# Project layout & deployment
- The Python package lives in `fundy/code`.
- Deployed to the remote (Jupyter) server via `rsync`, run through a `justfile` target.
