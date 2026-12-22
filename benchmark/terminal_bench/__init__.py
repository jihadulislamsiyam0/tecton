"""Canonical Harbor entry point for the Terminal-Bench adapter."""

import os

# Set the single-component guard before importing the Tecton agent.
os.environ.setdefault("TECTON_SKIP_BOOT", "1")

from benchmark.terminal_bench.agent import TectonTerminalBenchAgent  # noqa: E402

__all__ = ["TectonTerminalBenchAgent"]
