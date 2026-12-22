"""C2 framework tools — Havoc and Sliver integrations.

Exposes tools for managing Havoc teamserver operations and the standalone
Sliver client console in the engagement sandbox.
"""

from tecton.tools.c2.havoc import C2_HAVOC_TOOLS
from tecton.tools.c2.sliver import C2_SLIVER_TOOLS

__all__ = ["C2_HAVOC_TOOLS", "C2_SLIVER_TOOLS"]
