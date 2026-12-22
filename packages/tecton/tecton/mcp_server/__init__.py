"""Tecton engagement MCP server.

Exposes Tecton engagement control — list graphs, start/monitor/cancel an
engagement, and pull findings — over the Model Context Protocol so external
agent runtimes such as OpenClaw and Hermes can drive Tecton as a tool.

The server SDK (``mcp``) is an optional dependency: install with
``pip install 'tecton[mcp]'``. Importing this package is safe without it;
only :func:`main` and :func:`tecton.mcp_server.server.build_server`
require the SDK.
"""

from __future__ import annotations

from tecton.mcp_server.__main__ import main
from tecton.mcp_server.config import ServerConfig, load_config

__all__ = ["ServerConfig", "load_config", "main"]
