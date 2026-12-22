# tecton-core

The Tecton contract layer. Pure types, protocols, plugin contracts,
and registry primitives — zero `langchain` / `langgraph` / `deepagents`
runtime dependency. Suitable to import from any context: CLI tooling,
serverless workers, type-checking-only environments.

Stable surface for plugin authors and downstream commercial layers
(e.g. dashboards, B2B API services). See the umbrella
[`README.md`](../../README.md) and the design spec at
[current extension contract](../../docs/design/extension-contract.md).

## Install

```bash
pip install tecton-core
```

Most consumers should install `tecton` (which depends on this) or
`tecton-sdk` (the plugin-author entrypoint).
