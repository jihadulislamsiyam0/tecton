<p align="center">
  <img src="assets/tecton-banner.svg" alt="Tecton - Autonomous Offensive Security" width="100%">
</p>

<p align="center">
  <strong>Tecton is an open-source autonomous offensive-security platform for authorized red-team engagements.</strong>
</p>

<p align="center">
  <a href="README.md">English</a>
  · <a href="README_KO.md">한국어</a>
  · <a href="https://github.com/jihadulislamsiyam0/tecton">Repository</a>
</p>

<p align="center">
  <a href="https://github.com/jihadulislamsiyam0/tecton/stargazers"><img src="https://img.shields.io/github/stars/jihadulislamsiyam0/tecton?style=for-the-badge&amp;logo=github&amp;label=Stars" alt="GitHub stars"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-Apache_2.0-blue?style=for-the-badge" alt="Apache 2.0 license"></a>
  <a href="https://github.com/jihadulislamsiyam0/tecton/actions"><img src="https://img.shields.io/github/actions/workflow/status/jihadulislamsiyam0/tecton/ci.yml?style=for-the-badge&amp;label=CI" alt="CI status"></a>
</p>

> [!IMPORTANT]
> Tecton is in active migration. The source edition and Docker Compose stack
> are the most complete public surface. Native Rust components, the Tauri shell,
> and mobile work do not represent the same release stage.

## Edition status

| Edition | Status | Public surface |
| --- | --- | --- |
| **Source edition** | Available | Docker Compose, terminal CLI, onboarding, agents, and sandbox |
| **Rust runtime** | In active migration | Quantum Agent, native scanner, and native web fetcher |
| **Desktop edition** | Development | Tauri shell under `clients/desktop`; not a published installer |
| **Mobile edition** | Planned | No public source or installer |

The interactive website and preview assets are product demonstrations. They
are not installers or release claims.

## What Tecton provides

- **Operator-approved engagements** with Rules of Engagement and operation plans.
- **Real kill-chain workflows** across recon, exploitation, lateral movement,
  post-exploitation, and reporting.
- **Interactive offensive tools** in persistent tmux sessions, including tools
  that enter command prompts.
- **Specialist agents** for domain, cloud, identity, reversing, vulnerability,
  and analytical work.
- **Two-plane isolation** for management and a dedicated Kali sandbox network.
- **Evidence retention** through the engagement work store and knowledge graph.
- **Credential-aware models** with tier profiles and provider fallback.

Tecton adapts to the evidence and approved objectives instead of acting as a
one-shot nmap-and-report wrapper.

## Quick start

### Requirements

- Docker with Docker Compose v2
- Git
- macOS, Linux, or Windows with WSL2
- Written authorization and Rules of Engagement

Clone this repository and start the source stack:

```bash
git clone https://github.com/jihadulislamsiyam0/tecton.git
cd tecton
./tecton.sh
```

Lifecycle commands:

```bash
./tecton.sh smoke
./tecton.sh status
./tecton.sh stop
./tecton.sh clean
```

The launcher builds the local launcher and images, starts Docker Compose,
opens onboarding, and launches the terminal CLI.

## Package installers

No repository-owned package installer is published in this edition yet. Until
an installer and immutable release artifact are added, use the source workflow
above and review all scripts before execution.

## Rust migration

Native Rust sources live under `runtime/`:

- `runtime/quantum-agent` - Quantum Agent runtime, OPPLAN, work store,
  artifacts, engagement utilities, evidence, reporting, and workflows.
- `runtime/sandbox-scanner` - native Rust scanning binary.
- `runtime/sandbox-web` - native Rust web fetcher with WAF detection.

The Tauri shell is under `clients/desktop/src-tauri`. The Python framework and
SDK remain under `packages/` until migration parity is complete.

- [Rust migration roadmap](docs/architecture/rust-migration-roadmap.md)
- [Rust v3 parity record](docs/v3-parity.md)

## Terminal experience

| Command | Purpose |
| --- | --- |
| `/help` | Show commands and shortcuts |
| `/model` | Select or inspect a model profile |
| `/status` | Inspect session and service state |
| `/plan` | Enter optional Plan mode |
| `/mode red` | Use Red operations |
| `/mode blue` | Use Blue investigation |
| `/sessions` | Browse saved conversations |
| `/resume` | Continue paused work |
| `/new` | Start a fresh conversation |
| `/quit` | Leave the terminal CLI |

Enter sends input. Shift+Enter, Alt+Enter, or Ctrl+J inserts a line.
Esc closes focused UI first and can pause active work.

See the complete [CLI reference](docs/cli-reference.md).

## Coding-agent integration

Register Tecton with Claude Code or Codex after starting the services:

```bash
claude mcp add --scope user tecton -- tecton mcp serve
codex mcp add tecton -- tecton mcp serve
tecton skill install
```

Read [the external-agent integration guide](docs/integrations/external-agents.md).

## Library integration

```bash
pip install tecton
pip install "tecton[neo4j]"
```

The Python SDK provides agent factories, middleware, tools, plugins, and skills.
Running agents still require the Tecton services or compatible local endpoints.

See [Tecton as a library](docs/library-usage.md).

## Architecture

<p align="center">
  <img src="assets/tecton_infra.svg" alt="Tecton management and sandbox architecture" width="680">
</p>

- `tecton-net` carries LiteLLM, PostgreSQL, Neo4j, LangGraph, Skillogy, and
  management services.
- `sandbox-net` carries the Kali sandbox and authorized target environment.
- Specialist workloads start dynamically only when the engagement requests
  them.
- Neo4j remains reachable across the two-plane architecture to preserve
  engagement findings.

Read [the architecture overview](docs/architecture.md) and
[engagement workflow](docs/engagement-workflow.md).

## Models

Tecton builds primary and fallback chains from the credentials available to the
operator.

| Profile | Agent tiers | Use case |
| --- | --- | --- |
| `eco` | High for core work, lower for recon and auxiliary agents | Standard production use |
| `max` | High for every agent | High-value engagements |
| `test` | Low for every agent | Development and CI |

Configure providers and credentials with `tecton onboard`. See
[the model reference](docs/models.md).

## Documentation

| Topic | Documentation |
| --- | --- |
| Installation | [Getting started](docs/getting-started.md) |
| Setup | [Setup guide](docs/setup-guide.md) |
| Terminal | [CLI reference](docs/cli-reference.md) |
| Engagements | [Engagement workflow](docs/engagement-workflow.md) |
| Rules of Engagement | [RoE provisioning](docs/roe-provisioning.md) |
| Agents | [Agent roster](docs/agents.md) |
| Architecture | [Architecture](docs/architecture.md) |
| Knowledge graph | [Knowledge graph](docs/knowledge-graph.md) |
| Skills | [Skills](docs/skills.md) |
| Extensions | [Extension contract](docs/design/extension-contract.md) |
| Contributing | [Contributing](docs/contributing.md) |
| Documentation map | [Documentation index](docs/README.md) |

## Benchmarks

Published XBOW validation results:

| Difficulty | Pass rate |
| --- | --- |
| Level 1 | 45 / 45 (100%) |
| Level 2 | 50 / 51 (98.0%) |
| Level 3 | 7 / 8 (87.5%) |
| Overall | 102 / 104 (98.08%) |

See [the benchmark results](benchmark/results/README.md),
[comparison](docs/benchmark-comparison.md), and [benchmark index](benchmark/README.md).

## Contributing

```bash
git clone https://github.com/jihadulislamsiyam0/tecton.git
cd tecton
make dogfood
make dev
```

Read [CONTRIBUTING.md](CONTRIBUTING.md) and the
[contributor guide](docs/contributing.md). Use the repository review and branch
protection process for every change.

## Safety

Use Tecton only on systems and networks for which you have explicit authorization.
Preserve the Rules of Engagement for every run.

You are responsible for how you use this software. The authors and contributors
assume no liability for misuse.

## License

Licensed under [Apache-2.0](LICENSE). Third-party license notices remain
applicable; see [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md).
