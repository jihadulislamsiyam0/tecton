"""Tests for the standalone Sliver console C2 tool surface."""

from __future__ import annotations

import json
from typing import Any

import pytest

from tecton.tools.c2 import sliver


def _capture(monkeypatch: pytest.MonkeyPatch) -> list[dict[str, Any]]:
    calls: list[dict[str, Any]] = []

    async def fake_run_bash(
        command: str,
        *,
        description: str,
        config: Any,
        session: str = "main",
        is_input: bool = False,
        timeout: int = 120,
    ) -> str:
        calls.append(
            {
                "command": command,
                "description": description,
                "session": session,
                "is_input": is_input,
                "timeout": timeout,
            }
        )
        return "ok"

    monkeypatch.setattr(sliver, "_run_bash", fake_run_bash)
    return calls


@pytest.mark.asyncio
async def test_console_command_runs_as_interactive_input_in_c2_session(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    calls = _capture(monkeypatch)
    coroutine = sliver.sliver_console_command.coroutine
    assert coroutine is not None
    result = await coroutine(command="sessions", timeout=30, config={})
    payload = json.loads(result)
    assert payload["command"] == "sessions"
    assert calls == [
        {
            "command": "sessions",
            "description": "Send a command to the Sliver C2 console",
            "session": "c2",
            "is_input": True,
            "timeout": 30,
        }
    ]


@pytest.mark.asyncio
async def test_console_command_rejects_multiline_and_empty_input(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    calls = _capture(monkeypatch)
    coroutine = sliver.sliver_console_command.coroutine
    assert coroutine is not None
    for command in ("", "sessions\nwhoami"):
        payload = json.loads(await coroutine(command=command, config={}))
        assert "error" in payload
    assert calls == []


@pytest.mark.asyncio
async def test_start_listener_builds_validated_sliver_command(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    calls = _capture(monkeypatch)
    coroutine = sliver.sliver_start_listener.coroutine
    assert coroutine is not None
    payload = json.loads(
        await coroutine(
            protocol="https",
            lhost="0.0.0.0",
            lport=8443,
            domain="c2.example.test",
            config={},
        )
    )
    assert payload["sent"] is True
    assert payload["command"] == "https --lhost 0.0.0.0 --lport 8443 --domain c2.example.test"
    assert calls[0]["session"] == "c2"

    bad = json.loads(await coroutine(protocol="https", lport=70000, config={}))
    assert "error" in bad
    dns_missing_domain = json.loads(await coroutine(protocol="dns", config={}))
    assert "error" in dns_missing_domain


@pytest.mark.asyncio
async def test_generate_implant_uses_fast_flags_and_safe_workspace_path(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    calls = _capture(monkeypatch)
    coroutine = sliver.sliver_generate_implant.coroutine
    assert coroutine is not None
    payload = json.loads(
        await coroutine(
            os_type="linux",
            arch="amd64",
            host="c2-sliver",
            port=8888,
            protocol="mtls",
            output_dir="/workspace/exploit",
            name="linux_beacon",
            config={},
        )
    )
    assert payload["sent"] is True
    command = payload["command"]
    assert "--skip-symbols" in command
    assert "--save /workspace/exploit/" in command
    assert "--name linux_beacon" in command
    assert calls[0]["timeout"] == 300

    traversal = json.loads(
        await coroutine(
            os_type="linux",
            arch="amd64",
            host="c2-sliver",
            output_dir="/workspace/../etc",
            config={},
        )
    )
    assert "error" in traversal
    bad_os = json.loads(
        await coroutine(
            os_type="solaris",
            arch="amd64",
            host="c2-sliver",
            config={},
        )
    )
    assert "error" in bad_os


def test_c2_tools_are_wired_into_active_agents() -> None:
    from tecton.agents.standard import exploit, postexploit

    for tools in (exploit._STANDARD_TOOLS, postexploit._STANDARD_TOOLS):
        assert "sliver_console_command" in tools
        assert "sliver_generate_implant" in tools
        assert "havoc_task_agent" in tools
