# tecton-sdk

The Tecton plugin author entrypoint. Re-exports the `tecton-core`
contracts, ships pytest fixtures, and provides a scaffolding CLI for
creating new plugin packages.

A complete plugin can be written importing only from `tecton_sdk`:
no underscore-prefixed framework internals required.

See the umbrella [`README.md`](../../README.md) and the design spec at
[current extension contract](../../docs/design/extension-contract.md).

## Install

```bash
pip install tecton-sdk
```

For test fixtures and scaffolding:

```bash
pip install "tecton-sdk[testing]"      # FakeBackend / FakeLLM
pip install "tecton-sdk[fixtures]"     # live framework-backed fixtures
```
