"""Contract tests for Rust Quantum plugin selection in the rendered stack."""

from __future__ import annotations

import os
import shutil
import subprocess
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "docker-compose.yml"
QUANTUM = ROOT / "docker-compose.quantum.yml"


@pytest.fixture(autouse=True)
def _ensure_dotenv():
    """``docker compose config`` needs a .env for the base stack."""
    env_file = ROOT / ".env"
    created = False
    if not env_file.exists():
        env_file.write_text("")
        created = True
    yield
    if created:
        env_file.unlink(missing_ok=True)


def _render_plugins(value: str | None) -> str:
    if shutil.which("docker") is None:
        pytest.skip("docker CLI not available")
    env = {
        **os.environ,
        "TECTON_QUANTUM_UID": "1000",
        "TECTON_QUANTUM_GID": "1000",
        "TECTON_QUANTUM_MODEL": "compose-contract",
    }
    if value is None:
        env.pop("TECTON_PLUGINS", None)
    else:
        env["TECTON_PLUGINS"] = value
    result = subprocess.run(
        ["docker", "compose", "-f", str(BASE), "-f", str(QUANTUM), "config"],
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    rendered = yaml.safe_load(result.stdout)
    return rendered["services"]["langgraph"]["environment"]["TECTON_PLUGINS"]


def test_quantum_plugins_default_to_standard() -> None:
    assert _render_plugins(None) == "standard"


def test_quantum_plugins_propagate_explicit_bundles() -> None:
    assert _render_plugins("standard,plugins") == "standard,plugins"
