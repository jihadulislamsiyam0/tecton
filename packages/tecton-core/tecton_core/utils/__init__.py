"""Utility modules for the Tecton contract layer.

Pure stdlib + pydantic helpers — config loaders, logging setup. Imported
by the framework (``tecton_core.utils.config``, ``tecton_core.utils.logging``
shims) and freely usable by plugin authors.
"""

from __future__ import annotations

from tecton_core.utils import config, logging

__all__ = ["config", "logging"]
