"""Stability snapshot — every public ``tecton-sdk`` name imports.

Spec §6.3 lists the SDK single-import surface that plugin authors
rely on. This test locks in the plugin-author symbols, the testing fakes and the
``tecton_sdk.host`` integration surface so a removed re-export fails CI.

See ``packages/tecton-core/tests/test_public_api_stability.py``
for the corresponding core-layer snapshot.
"""

from __future__ import annotations

import importlib
from typing import Any

import pytest

SDK_PUBLIC_API: tuple[tuple[str, str], ...] = (
    # Protocols (7)
    ("tecton_sdk", "BackendProtocol"),
    ("tecton_sdk", "MiddlewareProtocol"),
    ("tecton_sdk", "ToolProtocol"),
    ("tecton_sdk", "CallbackProtocol"),
    ("tecton_sdk", "LLMProtocol"),
    ("tecton_sdk", "SandboxProtocol"),
    ("tecton_sdk", "AgentProtocol"),
    # Slot enum + constants (3)
    ("tecton_sdk", "MiddlewareSlot"),
    ("tecton_sdk", "SAFETY_CRITICAL_SLOTS"),
    ("tecton_sdk", "SLOTS_PER_ROLE"),
    # Focused contributions (5)
    ("tecton_sdk", "ToolContribution"),
    ("tecton_sdk", "MiddlewareContribution"),
    ("tecton_sdk", "PromptContribution"),
    ("tecton_sdk", "SubAgentContribution"),
    ("tecton_sdk", "SafetyDeclaration"),
    # Plugin loader (3)
    ("tecton_sdk", "PluginBundle"),
    ("tecton_sdk", "SubAgentSpec"),
    ("tecton_sdk", "is_bundle_enabled"),
    # Registry (8)
    ("tecton_sdk", "PluginRegistry"),
    ("tecton_sdk", "PluginInfo"),
    ("tecton_sdk", "PluginConflictWarning"),
    ("tecton_sdk", "RoleRegistry"),
    ("tecton_sdk", "RoleSpec"),
    ("tecton_sdk", "RoleResolution"),
    ("tecton_sdk", "SafetyRegistry"),
    ("tecton_sdk", "SkillSourceRegistry"),
    # Testing fakes (3)
    ("tecton_sdk.testing", "FakeBackend"),
    ("tecton_sdk.testing", "FakeLLM"),
    ("tecton_sdk.testing", "FakeSandbox"),
    # Scaffold entry (CLI also wired via [project.scripts])
    ("tecton_sdk.scaffold", "app"),
    # Host integration surface (tecton-sdk[host]) — runtime integration
    # for hosts that run agents in-process. Re-exports framework code.
    ("tecton_sdk.host", "HOST_RUN_CONFIGURABLE_KEYS"),
    ("tecton_sdk.host", "HostRunConfigurable"),
    ("tecton_sdk.host", "SKILLS_LOCAL_PATH"),
    ("tecton_sdk.host", "HTTPTransportSandbox"),
    ("tecton_sdk.host", "OpenShellSandbox"),
    ("tecton_sdk.host", "build_sandbox_backend"),
    ("tecton_sdk.host", "configure_openshell_resolver"),
    ("tecton_sdk.host", "get_sandbox"),
    ("tecton_sdk.host", "is_openshell_sandbox"),
    ("tecton_sdk.host", "make_agent_backend"),
    ("tecton_sdk.host", "set_sandbox"),
    ("tecton_sdk.host", "EngagementFilesystemBackend"),
    ("tecton_sdk.host", "rebind_sandbox_per_run"),
    ("tecton_sdk.host", "workspace_from_runtime"),
    ("tecton_sdk.host", "LLMFactory"),
    ("tecton_sdk.host", "SafetyOverrideViolation"),
    ("tecton_sdk.host", "build_middleware"),
    ("tecton_sdk.host", "build_tools"),
    ("tecton_sdk.host", "create_soundwave_agent"),
    ("tecton_sdk.host", "iter_override_bundles"),
    ("tecton_sdk.host", "resolve_prompt_overrides"),
    ("tecton_sdk.host", "resolve_role_model"),
    ("tecton_sdk.host", "ModelOverridesState"),
    ("tecton_sdk.host", "ProxyKeyState"),
    ("tecton_sdk.host", "SubagentTranscriptState"),
    ("tecton_sdk.host", "reduce_converging_value"),
)


@pytest.mark.parametrize(("module_name", "attr"), SDK_PUBLIC_API)
def test_sdk_public_name_importable(module_name: str, attr: str) -> None:
    module = importlib.import_module(module_name)
    value: Any = getattr(module, attr, None)
    assert value is not None, (
        f"{module_name}.{attr} returned None — accidental removal? "
        f"If intentional, update this manifest + CHANGELOG together."
    )


def test_sdk_manifest_count_unchanged() -> None:
    """Snapshot the manifest size."""
    expected = 56
    actual = len(SDK_PUBLIC_API)
    assert actual == expected, (
        f"SDK_PUBLIC_API has {actual} entries, expected {expected}. "
        f"If intentional, bump this number AND update the CHANGELOG."
    )
