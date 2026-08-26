"""fundy: importing this package starts the FastAPI/WebSocket server in the background."""

import threading

import uvicorn

from .config import load_port
from .server import app, start_time

__all__ = ["app", "start_time"]

_port = load_port()
_config = uvicorn.Config(app, host="0.0.0.0", port=_port, log_level="info")
_server = uvicorn.Server(_config)
_thread = threading.Thread(target=_server.run, daemon=True)
_thread.start()
