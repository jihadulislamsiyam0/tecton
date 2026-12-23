# Tecton

<p align="center">
  <img src="assets/logo_banner.png" alt="Tecton" width="720">
</p>

<p align="center">
  <strong>An open-source, autonomous offensive-security platform for authorized red-team engagements.</strong>
</p>

<p align="center">
  <a href="README_KO.md">한국어</a>
  · <a href="https://tecton.red">Website</a>
  · <a href="https://docs.tecton.red">Documentation</a>
  · <a href="https://discord.gg/TZUYsZgrRG">Discord</a>
</p>

<p align="center">
  <a href="https://github.com/jihadulislamsiyam0/tecton/stargazers"><img src="https://img.shields.io/github/stars/jihadulislamsiyam0/tecton?style=for-the-badge" alt="GitHub stars"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-Apache%202.0-blue?style=for-the-badge" alt="Apache 2.0 license"></a>
</p>

> [!IMPORTANT]
> Tecton is moving from a Python/Go/TypeScript transition stack to native Rust
> services. The source run remains the most complete public edition. Legacy
> Python and Docker surfaces are retained while the Rust migration reaches
> feature and parity gates.

## Current editions

| Edition | Status | What it provides |
| --- | --- | --- |
| **Source edition** | Available | Full Docker Compose stack, terminal CLI, onboarding, agents, sandbox, and operational tooling |
| **Rust runtime** | In active migration | Native Quantum Agent, scanner, and web fetcher components under `runtime/` |
| **Desktop shell** | Development | A Tauri shell under `clients/desktop` that is not yet a published installer |
| **Mobile edition** | Planned | No public source or installer is currently available |

The interactive website preview is separate from the OSS installer and does not
represent a desktop or mobile release.

## What Tecton does

Tecton coordinates authorized offensive-security work as an engagement rather
than as a collection of isolated scanners.

- **Plans and executes against objectives** using operator-approved Rules of
  Engagement and an operation plan.
- **Runs interactive offensive tools** in persistent sessions, including tools
  that require a prompt or follow-up input.
- **Uses specialist agents** for reconnaissance, exploitation,
  post-exploitation, vulnerability research, cloud and identity work,
  reversing, and analysis.
- **Isolates operations** across a management plane and a dedicated Kali sandbox
  network.
- **Preserves engagement evidence** in the work store and knowledge graph.
- **Supports multiple model providers** through a credentials-aware fallback
  chain.

Tecton is not a scanner wrapper. It pursues an approved objective, adapts
between techniques, and records how a finding was reached.

## Start from source

### Prerequisites

- Docker with Docker Compose v2
- Git
- A supported host: macOS, Linux, or Windows with WSL2
- An authorized target and Rules of Engagement

Clone and start the local stack:

```bash
git clone https://github.com/jihadulislamsiyam0/tecton.git
cd tecton
./tecton.sh
```

Useful lifecycle commands:

```bash
./tecton.sh smoke
./tecton.sh status
./tecton.sh stop
./tecton.sh clean
```

The source launcher builds the Go launcher and local images, starts the
Docker Compose services, opens onboarding, and launches the terminal CLI.

### Legacy transition installer

The legacy Python/Compose installer is a transition release, not the native
Rust edition. Inspect the installer before execution.

**macOS, Linux, and WSL2**

```bash
curl -fsSL https://tecton.red/install -o /tmp/tecton-install.sh
less /tmp/tecton-install.sh
bash /tmp/tecton-install.sh

tecton onboard
tecton
```

**Native Windows PowerShell**

```powershell
$installer = Join-Path $env:TEMP 'tecton-install.ps1'
$source = Invoke-WebRequest 'https://tecton.red/install.ps1'
$installerSource = $source.Content
$installerSource
& ([scriptblock]::Create($installerSource))

tecton onboard
tecton
```

> Reviewing and approving remote commands is the safest installer workflow.
> Do not pipe an installer directly to a shell without inspecting it.

## Rust migration

The native Rust workspace is under `runtime/`:

- `runtime/quantum-agent` - Quantum Agent runtime, operation plans, work store,
  artifacts, engagement utilities, evidence, reporting, research, and workflow
  support.
- `runtime/sandbox-scanner` - Native Rust scanning binary.
- `runtime/sandbox-web` - Native Rust web fetcher with WAF detection and
  session pooling.

The desktop Tauri shell is under `clients/desktop/src-tauri`. The Python
framework and SDK packages remain in `packages/` until migration parity gates
are complete.

Follow the implementation state in the
[Rust migration roadmap](docs/architecture/rust-migration-roadmap.md) and the
[v3 parity record](docs/v3-parity.md).

## Use the terminal

```text
/help       Show commands and keyboard shortcuts
/model      Choose or inspect a model profile
/status     Inspect the current session and connections
/plan       Enter optional Plan mode
/mode red   Use Red operations
/mode blue  Use Blue investigation
/sessions   Browse saved conversations
/resume     Continue a saved session
/new        Start a fresh conversation without changing authorization
/quit       Leave the terminal CLI
```

Enter sends a message. Shift+Enter, Alt+Enter, or Ctrl+J inserts a line.
Use `/plan` for planning documents and `/mode blue` for a defensive
investigation.

See the complete [CLI reference](docs/cli-reference.md).

## Connect a coding agent

After starting Tecton, register its MCP server:

```bash
claude mcp add --scope user tecton -- tecton mcp serve
codex mcp add tecton -- tecton mcp serve
```

Then add the operator guide:

```bash
tecton skill install
```

See the [external agent integration guide](docs/integrations/external-agents.md).

## Use Tecton as a library

```bash
pip install tecton
pip install "tecton[neo4j]"
```

The SDK package provides agent factories, middleware, tools, plugins, and skills.
It routes model and sandbox work to running Tecton services. Read
[Tecton as a library](docs/library-usage.md) for the integration model.

## Architecture

<p align="center">
  <img src="assets/tecton_infra.svg" alt="Tecton infrastructure" width="680">
</p>

Tecton separates the always-on management plane from the operational sandbox:

- `tecton-net` carries LiteLLM, PostgreSQL, Neo4j, LangGraph, Skillogy, and
  management services.
- `sandbox-net` carries the Kali sandbox, C2 services, and authorized targets.
- Neo4j is reachable from both planes so the agent can preserve evidence while
  execution remains isolated in the sandbox.
- Specialist workloads are started dynamically only when an engagement calls
  for them.

Read the [architecture overview](docs/architecture.md) and
[engagement workflow](docs/engagement-workflow.md).

## Models

Tecton supports provider fallback profiles that can select models by agent tier:

| Profile | Behavior | Best for |
| --- | --- | --- |
| `eco` | High for core planners and execution, lower for recon and auxiliary work | Standard production use |
| `max` | High tier for every agent | High-value engagements |
| `test` | Low tier for every agent | Development and CI |

Supported provider surfaces include Anthropic, OpenAI, Google Gemini, MiniMax,
DeepSeek, xAI, Mistral, OpenRouter, Nvidia NIM, and local Ollama. Credential
fallback and OAuth providers are configured with `tecton onboard`.

See [Models and provider configuration](docs/models.md).

## Documentation

| Topic | Documentation |
| --- | --- |
| Installation | [Getting started](docs/getting-started.md) |
| Complete setup | [Setup guide](docs/setup-guide.md) |
| Terminal usage | [CLI reference](docs/cli-reference.md) |
| Operating engagements | [Engagement workflow](docs/engagement-workflow.md) |
| Rules of Engagement | [RoE provisioning](docs/roe-provisioning.md) |
| Agent and middleware system | [Agents](docs/agents.md) |
| Architecture | [Architecture](docs/architecture.md) |
| Knowledge graph | [Knowledge graph](docs/knowledge-graph.md) |
| Skills | [Skills](docs/skills.md) |
| Extension architecture | [Extension contract](docs/design/extension-contract.md) |
| Testing and contribution | [Contributing](docs/contributing.md) |
| Documentation map | [Documentation index](docs/README.md) |

## Benchmarks

Tecton publishes benchmark evidence for the XBOW validation suite.

| Difficulty | Pass rate |
| --- | --- |
| Level 1 | 45 / 45 (100%) |
| Level 2 | 50 / 51 (98.0%) |
| Level 3 | 7 / 8 (87.5%) |
| Overall | 102 / 104 (98.08%) |

See the [benchmark results](benchmark/results/README.md), [comparison](docs/benchmark-comparison.md),
and [methodology](benchmark/README.md).

## Contributing

Before opening a pull request:

1. Request approval for first-time contribution work.
2. Create a focused branch or task worktree.
3. Run the relevant local checks.
4. Use the repository pull request protections and review process.

```bash
git clone https://github.com/jihadulislamsiyam0/tecton.git
cd tecton
make dogfood  # Full source UX
make dev      # Development stack
```

Read [CONTRIBUTING.md](CONTRIBUTING.md) and the
[contributor guide](docs/contributing.md).

## Safety and authorization

Use Tecton only on systems and networks where you have explicit authorization
from the owner. Never add an unauthorized target to an engagement, and preserve
the Rules of Engagement used for every run.

You are responsible for how you use this software. The authors and contributors
assume no liability for misuse.

## License

Tecton is licensed under [Apache-2.0](LICENSE).

## Acknowledgements

Tecton builds on and integrates open-source projects including LangGraph,
LiteLLM, Neo4j, Playwright, Caddy, Fluent Bit, REA/Ghidra, and the security
knowledge datasets maintained by the broader community.

Third-party licenses and adaptation notices remain applicable:
[THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md).
