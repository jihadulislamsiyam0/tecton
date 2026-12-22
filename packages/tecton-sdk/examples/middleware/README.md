# tecton-example-middleware

A Tecton plugin (middleware) scaffolded by ``tecton-sdk plugin new``.

## Build + install

```bash
uv build
pip install dist/*.whl
```

After install, the framework's plugin loader discovers this contribution
via the ``tecton.middleware`` entry-point group.

## Test

```bash
pip install tecton-sdk[testing]
pytest
```

Use ``tecton_sdk.testing.FakeBackend`` / ``FakeLLM`` / ``FakeSandbox``
to write hermetic tests that don't need a live framework.
