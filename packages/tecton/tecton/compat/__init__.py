"""Retained legacy import shims for the core/framework/SDK split.

The planned 2.0.0 removal did not occur. New integrations should import core
contracts directly. Registration emits a migration warning; TECTON_NO_COMPAT
suppresses that warning and does not remove the per-file re-export modules.
"""

from __future__ import annotations

import os
import warnings

_REGISTERED: bool = False

_LEGACY_PATH_NOTES: tuple[tuple[str, str], ...] = (
    ("tecton.core.schemas", "tecton_core.types.engagement"),
    ("tecton.llm.models", "tecton_core.types.llm"),
    ("tecton.tools.research.graph", "tecton_core.types.kg"),
    ("tecton.plugin_loader", "tecton_core.plugin_loader"),
    ("tecton.core.config", "tecton_core.utils.config"),
    ("tecton.core.logging", "tecton_core.utils.logging"),
    (
        "tecton.agents.middleware_slots",
        "tecton_core.contracts.slots (enum/SLOTS_PER_ROLE only)",
    ),
)


def register_legacy_imports() -> None:
    """Enable the Phase 1 compat shim layer.

    Default-on via ``tecton.__init__`` (Phase 2 wires this);
    opt-out via ``TECTON_NO_COMPAT=1`` in the environment. Idempotent —
    repeated calls are no-ops.

    Emits a single ``DeprecationWarning`` per process listing the
    legacy → canonical path mapping so test logs surface the migration
    list. The legacy paths remain available; the warning is informational, not blocking.
    """
    global _REGISTERED
    if _REGISTERED:
        return
    if os.environ.get("TECTON_NO_COMPAT", "").strip().lower() in {"1", "true", "yes"}:
        _REGISTERED = True
        return

    lines = ["Tecton Phase 1 compat shims active. Prefer the following canonical paths:"]
    for legacy, canonical in _LEGACY_PATH_NOTES:
        lines.append(f"  - {legacy}  ->  {canonical}")
    warnings.warn(
        "\n".join(lines),
        DeprecationWarning,
        stacklevel=2,
    )
    _REGISTERED = True


__all__ = ["register_legacy_imports"]
