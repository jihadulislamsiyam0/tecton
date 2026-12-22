"""FastMCP server exposing Tecton engagement control to external agents.

This is the seam that makes external agent runtimes (OpenClaw, Hermes, or any
MCP client) able to *drive* Tecton like its CLI — from a phone, via those
agents' chat channels. The full surface:

- ``tecton_list_graphs`` / ``tecton_list_engagements`` — discover & resume
- ``tecton_start_engagement`` — launch an authorized engagement
- ``tecton_send_message`` — steer / answer / ``/model`` switch mid-run
- ``tecton_transcript`` — watch the orchestrator narrative incrementally
- ``tecton_watch`` — tail the live sub-agent stream for a few seconds
- ``tecton_engagement_state`` — inspect OPPLAN / scope / phase
- ``tecton_engagement_status`` / ``tecton_engagement_findings`` — status & SARIF
- ``tecton_cancel_engagement`` — stop a run

The server is a thin control plane. The red-team work runs inside the
Tecton LangGraph server (RoE enforcement, sandbox, knowledge-graph
persistence); this module only translates MCP tool calls into LangGraph runs
and reads persisted state/findings back.
"""

from __future__ import annotations

from typing import Any

from mcp.server.fastmcp import FastMCP

from tecton.mcp_server.auth import build_auth
from tecton.mcp_server.blue import BlueClient
from tecton.mcp_server.config import ServerConfig, load_config
from tecton.mcp_server.engagements import EngagementClient
from tecton.mcp_server.plugins import PluginClient
from tecton.mcp_server.tools_blue import register_blue_tools
from tecton.mcp_server.tools_interactive import register_interactive_tools
from tecton.mcp_server.tools_lifecycle import register_lifecycle_tools
from tecton.mcp_server.tools_plugins import register_plugin_tools


def build_server(
    config: ServerConfig | None = None,
    *,
    client: Any | None = None,
    blue_client: BlueClient | None = None,
    plugin_client: PluginClient | None = None,
    host: str = "127.0.0.1",
    port: int = 8765,
) -> FastMCP:
    """Construct the Tecton engagement MCP server with all tools registered.

    ``client`` injects a pre-built LangGraph SDK client (tests/embedding);
    production callers leave it ``None`` so it is created from ``config``.
    """
    cfg = config or load_config()
    engagements = EngagementClient(cfg, client=client)
    verifier, auth = build_auth(cfg, host=host, port=port)
    mcp = FastMCP("tecton", host=host, port=port, token_verifier=verifier, auth=auth)
    register_lifecycle_tools(mcp, engagements, cfg)
    register_interactive_tools(mcp, engagements)
    register_blue_tools(mcp, blue_client or BlueClient())
    register_plugin_tools(
        mcp, plugin_client or PluginClient(cfg.langgraph_url, timeout=cfg.request_timeout_seconds)
    )
    return mcp
