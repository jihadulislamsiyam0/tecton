"""Stability snapshot — every public ``tecton-core`` name imports.

Locks in the public surface so accidental removal / rename fails CI.
Spec §6.1 enumerates the SemVer-stable surface plugin authors and
downstream consumers can rely on at v1.0; this test asserts each
listed name is importable from its declared module.

To intentionally remove or rename a public name:
  1. Update this manifest in the same commit
  2. Update the CHANGELOG (and migration guide if the rename breaks
     callers)
  3. Bump the major version if at 1.0+
"""

from __future__ import annotations

import importlib
from typing import Any

import pytest

# (module, name) pairs. Every entry must resolve to an importable
# attribute. Reorganize by category for readability.
CORE_PUBLIC_API: tuple[tuple[str, str], ...] = (
    # tecton_core.types.engagement
    ("tecton_core.types.engagement", "RoE"),
    ("tecton_core.types.engagement", "OPPLAN"),
    ("tecton_core.types.engagement", "Finding"),
    ("tecton_core.types.engagement", "Evidence"),
    ("tecton_core.types.engagement", "Objective"),
    ("tecton_core.types.engagement", "AttackPath"),
    ("tecton_core.types.engagement", "ObjectivePhase"),
    ("tecton_core.types.engagement", "ObjectiveStatus"),
    ("tecton_core.types.engagement", "OpsecLevel"),
    ("tecton_core.types.engagement", "C2Tier"),
    ("tecton_core.types.engagement", "FindingSeverity"),
    ("tecton_core.types.engagement", "FindingConfidence"),
    ("tecton_core.types.engagement", "RemediationPriority"),
    ("tecton_core.types.engagement", "EngagementType"),
    ("tecton_core.types.engagement", "ScopeEntry"),
    ("tecton_core.types.engagement", "EscalationContact"),
    # tecton_core.types.engagement — OPPLAN objective lifecycle model
    ("tecton_core.types.engagement", "OBJECTIVE_STATUS_TRANSITIONS"),
    ("tecton_core.types.engagement", "OBJECTIVE_INVALIDATION_TRANSITIONS"),
    ("tecton_core.types.engagement", "RESOLVED_OBJECTIVE_STATUSES"),
    ("tecton_core.types.engagement", "ACTIONABLE_OBJECTIVE_STATUSES"),
    ("tecton_core.types.engagement", "PREREQUISITE_BOUND_OBJECTIVE_STATUSES"),
    ("tecton_core.types.engagement", "can_transition_objective"),
    ("tecton_core.types.engagement", "next_objective_statuses"),
    ("tecton_core.types.engagement", "ObjectiveOutcome"),
    # tecton_core.types.llm
    ("tecton_core.types.llm", "Tier"),
    ("tecton_core.types.llm", "AuthMethod"),
    ("tecton_core.types.llm", "ModelProfile"),
    ("tecton_core.types.llm", "Credentials"),
    ("tecton_core.types.llm", "ProxyConfig"),
    ("tecton_core.types.llm", "ModelAssignment"),
    ("tecton_core.types.llm", "LLMModelMapping"),
    # tecton_core.types.kg
    ("tecton_core.types.kg", "Node"),
    ("tecton_core.types.kg", "Edge"),
    ("tecton_core.types.kg", "NodeKind"),
    ("tecton_core.types.kg", "EdgeKind"),
    ("tecton_core.types.kg", "Severity"),
    ("tecton_core.types.kg", "KnowledgeGraph"),
    # tecton_core.types.roe — machine-readable RoE enforcement schema
    ("tecton_core.types.roe", "ScopeRule"),
    ("tecton_core.types.roe", "MachineEnforcement"),
    ("tecton_core.types.roe", "Decision"),
    ("tecton_core.types.roe", "evaluate_target"),
    ("tecton_core.types.roe", "evaluate_command"),
    # tecton_core.types.ocsf_event — AutoBot normalized event envelope
    ("tecton_core.types.ocsf_event", "OcsfEvent"),
    ("tecton_core.types.ocsf_event", "SignalType"),
    ("tecton_core.types.ocsf_event", "SeverityId"),
    ("tecton_core.types.ocsf_event", "Observable"),
    ("tecton_core.types.ocsf_event", "Metadata"),
    ("tecton_core.types.ocsf_event", "PROMOTED_FIELDS"),
    # tecton_core.types.event_store — event store query contract value types
    ("tecton_core.types.event_store", "EventPage"),
    ("tecton_core.types.event_store", "SourceInfo"),
    ("tecton_core.types.event_store", "StoreMetrics"),
    ("tecton_core.types.event_store", "IngestResult"),
    ("tecton_core.types.event_store", "SEARCHABLE_FIELDS"),
    # tecton_core.types.host — per-run configuration a trusted host passes
    ("tecton_core.types.host", "HostRunConfigurable"),
    ("tecton_core.types.host", "HOST_RUN_CONFIGURABLE_KEYS"),
    # tecton_core.protocols
    ("tecton_core.protocols", "BackendProtocol"),
    ("tecton_core.protocols", "MiddlewareProtocol"),
    ("tecton_core.protocols", "ToolProtocol"),
    ("tecton_core.protocols", "CallbackProtocol"),
    ("tecton_core.protocols", "LLMProtocol"),
    ("tecton_core.protocols", "SandboxProtocol"),
    ("tecton_core.protocols", "AgentProtocol"),
    ("tecton_core.protocols", "EventStoreProtocol"),
    ("tecton_core.protocols", "CoverageAdapterProtocol"),
    # tecton_core.contracts.slots
    ("tecton_core.contracts.slots", "MiddlewareSlot"),
    ("tecton_core.contracts.slots", "SAFETY_CRITICAL_SLOTS"),
    ("tecton_core.contracts.slots", "SLOTS_PER_ROLE"),
    # tecton_core.contracts.contributions
    ("tecton_core.contracts.contributions", "ToolContribution"),
    ("tecton_core.contracts.contributions", "MiddlewareContribution"),
    ("tecton_core.contracts.contributions", "PromptContribution"),
    ("tecton_core.contracts.contributions", "SubAgentContribution"),
    ("tecton_core.contracts.contributions", "SafetyDeclaration"),
    # tecton_core.registry
    ("tecton_core.registry", "PluginRegistry"),
    ("tecton_core.registry", "PluginInfo"),
    ("tecton_core.registry", "PluginConflictWarning"),
    ("tecton_core.registry", "RoleRegistry"),
    ("tecton_core.registry", "RoleSpec"),
    ("tecton_core.registry", "RoleResolution"),
    ("tecton_core.registry", "MiddlewareInfo"),
    ("tecton_core.registry", "ToolInfo"),
    ("tecton_core.registry", "OverrideInfo"),
    ("tecton_core.registry", "SafetyRegistry"),
    ("tecton_core.registry", "SkillSourceRegistry"),
    # tecton_core.plugin_loader (still here for back-compat;
    # contracts will eventually split into contracts/, registry/ per
    # spec §9.1 but the public symbol set stays the same).
    ("tecton_core.plugin_loader", "PluginBundle"),
    ("tecton_core.plugin_loader", "SubAgentSpec"),
    ("tecton_core.plugin_loader", "is_bundle_enabled"),
    ("tecton_core.plugin_loader", "load_plugin_tools"),
    ("tecton_core.plugin_loader", "load_plugin_middleware"),
    ("tecton_core.plugin_loader", "load_plugin_callbacks"),
    ("tecton_core.plugin_loader", "load_plugin_skill_sources"),
    ("tecton_core.plugin_loader", "load_subagents_for_parent"),
    ("tecton_core.plugin_loader", "load_plugin_agents"),
    # tecton_core.utils
    ("tecton_core.utils.config", "TectonConfig"),
    ("tecton_core.utils.config", "LLMConfig"),
    ("tecton_core.utils.config", "load_config"),
    ("tecton_core.utils.logging", "configure_logging"),
    ("tecton_core.utils.logging", "get_logger"),
)


@pytest.mark.parametrize(("module_name", "attr"), CORE_PUBLIC_API)
def test_public_name_importable(module_name: str, attr: str) -> None:
    """Each (module, name) in the manifest must resolve.

    Failures indicate accidental removal or rename — fix the
    implementation, or update both this manifest and the CHANGELOG
    in the same commit.
    """
    module = importlib.import_module(module_name)
    value: Any = getattr(module, attr, None)
    assert value is not None, (
        f"{module_name}.{attr} returned None — accidental removal? "
        f"If intentional, update this manifest + CHANGELOG together."
    )


def test_manifest_count_unchanged() -> None:
    """Snapshot the manifest size so silent drift surfaces.

    Bumping the count is fine in either direction — the test
    documents the intentional change in the diff. Lowering without
    a major-version bump is an audit signal.
    """
    # Update this number deliberately when adding/removing public names.
    # 2026-10-22: 75 -> 74, EnforcementMode removed (legacy audit/warn/enforce
    # modes retired; RoE now always fail-closed enforce). See CHANGELOG.
    # 2026-10-23: 74 -> 80, AutoBot OcsfEvent envelope added (OcsfEvent,
    # SignalType, SeverityId, Observable, Metadata, PROMOTED_FIELDS). See CHANGELOG.
    # 2026-10-23: 80 -> 86, AutoBot event-store query contract added
    # (EventStoreProtocol + EventPage, SourceInfo, StoreMetrics, IngestResult,
    # SEARCHABLE_FIELDS). See CHANGELOG.
    # 2026-10-23: 86 -> 87, AutoBot CoverageAdapterProtocol added. See CHANGELOG.
    expected = 97
    actual = len(CORE_PUBLIC_API)
    assert actual == expected, (
        f"CORE_PUBLIC_API has {actual} entries, expected {expected}. "
        f"If intentional, bump this number AND update the CHANGELOG."
    )
