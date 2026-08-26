"""Loads fundy's server configuration from config.yaml."""

from pathlib import Path

import yaml

DEFAULT_PORT = 8765

# config.yaml lives at the project root, one level above the fundy package.
CONFIG_PATH = Path(__file__).resolve().parent.parent / "config.yaml"


def load_port() -> int:
    if not CONFIG_PATH.exists():
        return DEFAULT_PORT
    with open(CONFIG_PATH) as f:
        data = yaml.safe_load(f) or {}
    return data.get("port", DEFAULT_PORT)
