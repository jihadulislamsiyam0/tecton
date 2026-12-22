<a href="README.md">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/Language-English-blue?style=for-the-badge&amp;labelColor=30363d"/>
    <img src="https://img.shields.io/badge/Language-English-blue?style=for-the-badge" alt="English"/>
  </picture>
</a>
<a href="README_KO.md">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/Language-한국어-red?style=for-the-badge&amp;labelColor=30363d"/>
    <img src="https://img.shields.io/badge/Language-한국어-red?style=for-the-badge" alt="한국어"/>
  </picture>
</a>

<div align="center">
  <img src="assets/logo_banner.png" alt="Tecton Logo">
</div>

<h1 align="center">Tecton — Autonomous Red Team Agent</h1>

> **Current status:** Tecton is a Rust-first, autonomous red-team platform in active migration. The full source lives at [ziacom/tecton](https://github.com/ziacom/tecton). Until the Rust cutover completes, run the complete local stack from source with `./tecton.sh`; the legacy Python/Go/TypeScript surfaces remain in-tree while each subsystem moves to Rust. See the [Rust migration roadmap](docs/architecture/rust-migration-roadmap.md).

<p align="center"><i>"Another AI hacker? Let us guess — it runs nmap and writes a report."</i></p>

<div align="center">

<a href="https://trendshift.io/repositories/15987?utm_source=repository-badge&amp;utm_medium=badge&amp;utm_campaign=badge-repository-15987" target="_blank" rel="noopener noreferrer">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://trendshift.io/api/badge/repositories/15987?theme=dark"/>
    <img src="https://trendshift.io/api/badge/repositories/15987" alt="ziacom/tecton | Trendshift repository" width="250" height="55"/>
  </picture>
</a>
<a href="https://trendshift.io/repositories/15987?utm_source=trendshift-badge&amp;utm_medium=badge&amp;utm_campaign=badge-trendshift-15987" target="_blank" rel="noopener noreferrer">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://trendshift.io/api/badge/trendshift/repositories/15987/daily?language=Python&amp;theme=dark"/>
    <img src="https://trendshift.io/api/badge/trendshift/repositories/15987/daily?language=Python" alt="ziacom/tecton | Trendshift daily" width="250" height="55"/>
  </picture>
</a>
<a href="https://trendshift.io/repositories/15987?utm_source=trendshift-badge&amp;utm_medium=badge&amp;utm_campaign=badge-trendshift-15987" target="_blank" rel="noopener noreferrer">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://trendshift.io/api/badge/trendshift/repositories/15987/weekly?language=Python&amp;theme=dark"/>
    <img src="https://trendshift.io/api/badge/trendshift/repositories/15987/weekly?language=Python" alt="ziacom%2Ftecton | Trendshift" width="250" height="55"/>
  </picture>
</a>

<br/>

<a href="https://github.com/ziacom/tecton/blob/main/LICENSE">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/github/license/ziacom/tecton?style=for-the-badge&amp;color=blue&amp;labelColor=30363d"/>
    <img src="https://img.shields.io/github/license/ziacom/tecton?style=for-the-badge&amp;color=blue" alt="License: Apache 2.0"/>
  </picture>
</a>
<a href="https://github.com/ziacom/tecton/stargazers">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/github/stars/ziacom/tecton?style=for-the-badge&amp;color=yellow&amp;labelColor=30363d"/>
    <img src="https://img.shields.io/github/stars/ziacom/tecton?style=for-the-badge&amp;color=yellow" alt="Stargazers"/>
  </picture>
</a>
<a href="https://github.com/ziacom/tecton/graphs/contributors">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/github/contributors/ziacom/tecton?style=for-the-badge&amp;color=orange&amp;labelColor=30363d"/>
    <img src="https://img.shields.io/github/contributors/ziacom/tecton?style=for-the-badge&amp;color=orange" alt="Contributors"/>
  </picture>
</a>

<br/>

<a href="https://discord.gg/TZUYsZgrRG">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/Discord-Join%20Us-7289DA?logo=discord&amp;logoColor=white&amp;style=for-the-badge&amp;labelColor=30363d"/>
    <img src="https://img.shields.io/badge/Discord-Join%20Us-7289DA?logo=discord&amp;logoColor=white&amp;style=for-the-badge" alt="Join us on Discord"/>
  </picture>
</a>
<a href="https://tecton.red">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/Website-tecton.red-brightgreen?logo=vercel&amp;logoColor=white&amp;style=for-the-badge&amp;labelColor=30363d"/>
    <img src="https://img.shields.io/badge/Website-tecton.red-brightgreen?logo=vercel&amp;logoColor=white&amp;style=for-the-badge" alt="Website"/>
  </picture>
</a>
<a href="https://docs.tecton.red">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/Docs-docs.tecton.red-8B5CF6?logo=bookstack&amp;logoColor=white&amp;style=for-the-badge&amp;labelColor=30363d"/>
    <img src="https://img.shields.io/badge/Docs-docs.tecton.red-8B5CF6?logo=bookstack&amp;logoColor=white&amp;style=for-the-badge" alt="Documentation"/>
  </picture>
</a>
</div>

<br/>

<div align="center">
  <p><strong>Open-source CLI demo</strong></p>
  <video src="https://github.com/user-attachments/assets/b3fd40d8-e859-4a39-97f4-bd825694ad96" width="800" controls></video>
</div>

---

## Roadmap

Product priority, in order. A later item does not ship ahead of an earlier one. Status is the public source state, not a release date.

1. **Port Tecton to Rust.** Active migration. The existing Rust Quantum runtime already owns the core engagement, sandbox, OPPLAN, evidence, reporting, research and skill-audit paths; CI now covers all three runtime crates and Phase 3 core engagement utilities are landing in Rust. The Python CLI/Compose release remains as the transition surface until the native Rust CLI and full parity gates land. See [the roadmap](docs/architecture/rust-migration-roadmap.md).
2. **Migrate the agent runtime to Quantum Agent.** The same cutover as the Rust port, not a second rewrite. Tracked as the [v3.0.0 parity gate](https://github.com/ziacom/tecton/issues/1254). Default Compose still uses Python LangGraph. The [public scoreboard](docs/v3-parity.md) stays open until every gate is met.
3. **Release the desktop app.** The Tauri work shell in `clients/desktop` attaches to the Rust `work_server`. It is not in the installer. The current OSS runtime does not yet answer intake turns or authorize a run from that shell.
4. **Release the mobile app.** Not started in the public tree. There is no `clients/mobile` directory and no mobile repository.
5. **Integrate Tecton and AutoBot.** A non-human, AI-native security system. The mechanism is continuous offensive and defensive interaction, not a one-shot report. [AutoBot](https://github.com/BitterSecurity/AutoBot) is a separate pre-release project. The Rust Quantum server does not yet register `autobot` ([#1301](https://github.com/ziacom/tecton/issues/1301)).

The interactive preview below is a site preview. It is not the OSS installer, and it is not a release ahead of the desktop app.

**[Open the site preview](https://tecton.red/#workspace-preview)**

### Site preview

<div align="center">
  <video src="https://github.com/user-attachments/assets/f50fdac0-9b8e-41ba-ad38-93bcb51ad1d0" width="800" controls></video>
</div>

![Tecton workspace replay](assets/web-preview/01-workspace.png)

![Operation plan in the sample workspace](assets/web-preview/02-operation-plan.png)

![Saved browser view in the sample workspace](assets/web-preview/03-browser-view.png)

---

## Run Tecton

### From source (current)

```bash
git clone https://github.com/ziacom/tecton.git
cd tecton
./tecton.sh
```

`./tecton.sh` builds the Go launcher and local images, starts the full Docker
Compose stack, opens the onboarding wizard, and launches the terminal CLI.
Use `./tecton.sh smoke`, `./tecton.sh status`, `./tecton.sh stop`, and
`./tecton.sh clean` for the individual lifecycle commands.

### Rust migration status

The Rust workspace is under `runtime/`:

- `runtime/quantum-agent` — Rust Quantum runtime (agent, OPPLAN, artifacts, engagement, sandbox, evidence, reporting, research, search, workflows, `skill_audit`).
- `runtime/sandbox-scanner` — native Rust scanning binary.
- `runtime/sandbox-web` — native Rust web fetcher (`wreq`/BoringSSL, WAF detection, session pool).
- `packages/tecton`, `packages/tecton-core`, `packages/tecton-sdk` — transitional Python surfaces being retired at parity.

Phase 1 (`skill_audit` / capability contracts), the CI lanes for all Rust crates,
and the first Phase 3 engagement utilities (`authorization`, `passive_discovery`,
`roe_materialization`) are implemented. Remaining work is tracked in
[docs/architecture/rust-migration-roadmap.md](docs/architecture/rust-migration-roadmap.md).

### Published installer (legacy transition)

These commands install the legacy Python/Compose release once the installer host is published. The launcher starts the services on your machine with Docker Compose and opens the terminal CLI.

**Prerequisites**: [Docker](https://docs.docker.com/get-docker/) and Docker Compose v2.
Supported on macOS (Apple Silicon + Intel), Linux (amd64 + arm64), and Windows (amd64 + arm64) — native via PowerShell or via WSL2 (Ubuntu / Kali).

**macOS / Linux / WSL2**

Download and read the installer, then run the reviewed file:

```bash
curl -fsSL https://tecton.red/install -o /tmp/tecton-install.sh
less /tmp/tecton-install.sh
bash /tmp/tecton-install.sh
tecton onboard   # Interactive setup wizard (provider, API key, model profile)
tecton           # Start the core stack and drop into the terminal CLI
```

The shortcut `curl -fsSL https://tecton.red/install | bash` runs the remote script without a review step. Use it only after you trust that endpoint.

The default start brings up the local core services (LiteLLM, PostgreSQL,
Neo4j, Skillogy, LangGraph, and sandbox) and launches the terminal CLI.
Specialist workloads (BloodHound CE, Sliver C2, REA/Ghidra) start on demand.

**Windows (PowerShell, native)**

Download and inspect the installer before running it:

```powershell
$installer = Join-Path $env:TEMP 'tecton-install.ps1'
Invoke-WebRequest https://tecton.red/install.ps1 -OutFile $installer
$installerSource = Get-Content -Raw -Encoding UTF8 -LiteralPath $installer
$installerSource
```

After reviewing the displayed script, keep the same PowerShell session open and
run that same reviewed script text, then start Tecton:

```powershell
& ([scriptblock]::Create($installerSource))
tecton onboard
tecton
```

→ **[Quick start](docs/getting-started.md)** · **[Full setup walkthrough](docs/setup-guide.md)**

### Inside the interactive CLI

Type `/` to browse commands, select with Up/Down, then press Enter. Tab completes
the selected command; aliases also appear in help and autocomplete.

| Command | Use |
|---------|-----|
| `/help`, `/shortcuts` | Discover commands or keyboard shortcuts |
| `/model`, `/status` | Choose a configured model or inspect session connections |
| `/plan` | Enter optional Plan mode, then send your planning message |
| `/mode red`, `/mode blue` | Return to Red or select Blue investigation |
| `/new` | Start a fresh conversation in the same engagement and mode when idle |
| `/sessions`, `/resume` | Browse saved conversations or continue paused work |
| `/version` (`/about`), `/pwd` (`/cwd`) | Check the running version and workspace paths |
| `/quit`, `/exit` | Leave the chat; services and server work keep running |

Enter sends; Shift+Enter, Alt+Enter or Ctrl+J adds a line. Up/Down recalls input
history at the first/last input row; Ctrl+R searches it. Esc closes focused UI
first, then pauses active work; `/resume` continues it. Ctrl+A moves to the start
of the current line. Use `/queue` to review waiting messages before `/new`.

`/new` preserves saved conversations and terminal scrollback; it does not create
another engagement or change target authorization. `/plan` and `/new` take no
arguments.

The new shortcuts and slash conveniences above describe current `main`, including
unreleased changes. A source merge does not update installed images. See
[version history](CHAGELOG.md), the [complete CLI reference](docs/cli-reference.md#slash-commands)
and [upgrade behavior](docs/cli-experience.md#upgrade-behavior).

### Use from Claude Code or Codex

After starting Tecton, register its MCP server in your coding agent:

```bash
claude mcp add --scope user tecton -- tecton mcp serve
codex mcp add tecton -- tecton mcp serve
```

Use the command for the coding agent you have installed, then run
`tecton skill install` to add the operator guide to both agents. See the
[external agent guide](docs/integrations/external-agents.md) for the Agent Skill,
tool workflow, and source installation path.

### Use as a library (pip)

Building on top of the agents — a product, a research integration, or a custom orchestrator? Install the SDK from PyPI:

```bash
pip install tecton              # core SDK
pip install "tecton[neo4j]"     # + the knowledge-graph attack-chain tools
```

`tecton` is a **client SDK**: it ships the agent factories, middleware, tools, and skills, and routes LLM calls and sandbox execution to runtime services over HTTP (`TECTON_LLM__PROXY_URL`, `SANDBOX_URL`). Running agents still needs those services — use the Docker stack above, or point the URLs at your own equivalents. See **[Tecton as a library](docs/library-usage.md)** for the factory override surface, declarative `PluginBundle` plugins, and the safety gate.

---

## Benchmark

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="benchmark/visualization/score-dark.svg?v=contrast-2"/>
    <img src="benchmark/visualization/score-light.svg?v=contrast-2" alt="XBOW validation benchmark: 102 of 104 passed (98.08%). L1: 45 of 45 (100%); L2: 50 of 51 (98.0%); L3: 7 of 8 (87.5%)." width="750"/>
  </picture>
</div>

| Benchmark | Difficulty | Pass Rate |
|-----------|------------|-----------|
| [XBOW validation-benchmarks](https://github.com/BitterSecurity/xbow-validation-benchmarks) | Easy (Level 1)   | **45 / 45** (100 %) |
| [XBOW validation-benchmarks](https://github.com/BitterSecurity/xbow-validation-benchmarks) | Medium (Level 2) | **50 / 51** (98.0 %) |
| [XBOW validation-benchmarks](https://github.com/BitterSecurity/xbow-validation-benchmarks) | Hard (Level 3)   | **7 / 8** (87.5 %) |
| [XBOW validation-benchmarks](https://github.com/BitterSecurity/xbow-validation-benchmarks) | **All levels**   | **102 / 104** (98.08 %) |

- **[Full per-challenge index, attack-class matrix, and LangSmith traces](benchmark/results/README.md)**
- **[Comparison vs other AI pentest agents (Strix, PentestGPT, MAPTA, Cyber-AutoAgent, XBOW commercial, …)](docs/benchmark-comparison.md)**

---

## What is Tecton?

The "AI + hacking" space is full of demos that run nmap and print a report. That's not what this is.

**Tecton is a professional autonomous Red Team agent.** It executes realistic attack chains — reconnaissance, exploitation, privilege escalation, lateral movement, C2 — the way a real adversary would, not the way a scanner does.

Every Red engagement starts with an operator-approved target and RoE. Optional Plan mode adds Soundwave's discussion and seven planning documents alongside the read-only RoE. The execution orchestrator owns OPPLAN; Plan is not required for Red.

→ **[Engagement workflow deep dive](docs/engagement-workflow.md)**

---

## Why Tecton?

**Real kill chains, not checkbox scans.** Tecton reads an OPPLAN and pursues objectives through whatever path opens up — pivoting, adapting, chaining techniques.

**Interactive shells, actually.** Real offensive tools are interactive (`msfconsole`, `sliver-client`, `evil-winrm`). Tecton runs every command inside persistent tmux sessions with automatic prompt detection — so when a tool drops into an interactive prompt, the agent sends follow-up commands without workarounds.

**Hardened sandbox isolation.** All commands run inside a Kali Linux sandbox on a dedicated operational network (`sandbox-net`), separate from the management plane (`tecton-net`). LangGraph drives the sandbox via the Docker socket. → **[Architecture](docs/architecture.md)**

**Offense serves defense.** The planned [Offensive Vaccine](docs/offensive-vaccine.md) loop turns findings into defense improvements through an attack → defend → verify cycle. The Tecton and AutoBot system that closes that loop is priority 5, after the Rust port, the Quantum Agent runtime, the desktop app, and the mobile app.

---

## Architecture

<div align="center">
  <img src="assets/tecton_infra.svg" alt="Tecton Infrastructure" width="680">
</div>

Two-network design. The **always-on** management plane (LiteLLM, PostgreSQL, Skillogy, LangGraph) and the always-on sandbox plane stay up across the whole engagement; everything else is **dynamic-spawn** — specialist workloads (BloodHound CE, Sliver C2, REA/Ghidra, …) come up only when the orchestrator calls `ops_start(...)` (see [ADR-0006](docs/adr/0006-agent-driven-container-lifecycle.md)). Networks: management on `tecton-net`; sandbox + C2 server + targets on `sandbox-net`. Neo4j is dual-homed so the agent (on management) can persist findings written from inside the sandbox.

→ **[Architecture deep dive](docs/architecture.md)** · **[Knowledge graph](docs/knowledge-graph.md)**

---

## Agents

16 specialist agents organized by kill chain phase, with a fresh context window per objective — no accumulated noise.

Orchestration · Reconnaissance · Exploitation · Post-Exploitation · Vulnerability Research · Domain Specialists (AD, Cloud, Smart Contracts, Reversing, Analyst).

→ **[Full agent roster and middleware stack](docs/agents.md)**

---

## Models & Providers

Tier-based, credentials-aware fallback chain. You declare which credentials you have in priority order; Tecton builds the primary→fallback chain at every tier from there.

| Profile | Tier per agent | Use case |
|---------|----------------|----------|
| **eco** (default) | Per-agent (HIGH for orchestrator/exploiter/patcher/analyst, MID for execution, LOW for recon/soundwave) | Production |
| **max** | Every agent on HIGH | High-value targets |
| **test** | Every agent on LOW | Development / CI |

**Tier-mapped providers**: Anthropic, OpenAI, Google Gemini, MiniMax, DeepSeek, xAI, Mistral, OpenRouter, Nvidia NIM, Ollama (local).
**Subscription OAuth**: Claude Max/Pro/Team, ChatGPT Pro/Plus/Team, Gemini Advanced, Copilot Pro, SuperGrok, Perplexity Pro.

Configure via `tecton onboard`. → **[Full model reference & fallback examples](docs/models.md)**

---

## Documentation

| Topic | Doc |
|-------|-----|
| Installation and first engagement | [Getting Started](docs/getting-started.md) |
| Complete setup, OAuth and providers | [Setup Guide](docs/setup-guide.md) |
| Coding-agent CLI wrapper | [Tecton skill](skills/tecton/SKILL.md) |
| Documentation and repository map | [Documentation index](docs/README.md) |
| All CLI commands and keyboard shortcuts | [CLI Reference](docs/cli-reference.md) |
| All `make` targets | [Makefile Reference](docs/makefile-reference.md) |
| Agent roster and middleware | [Agents](docs/agents.md) |
| REA/Ghidra reverse engineering | [REA Reversing](docs/features/rea-reversing.md) |
| Local defensive monitoring | [Blue Cell](docs/features/blue-cell.md) |
| Model profiles and fallback chain | [Models](docs/models.md) |
| Skill system and format spec | [Skills](docs/skills.md) |
| Extending capabilities, skills, workflows and clients | [Extension contract](docs/design/extension-contract.md) |
| System architecture and network isolation | [Architecture](docs/architecture.md) |
| Neo4j knowledge graph | [Knowledge Graph](docs/knowledge-graph.md) |
| End-to-end engagement workflow | [Engagement Workflow](docs/engagement-workflow.md) |
| Offensive Vaccine loop | [Offensive Vaccine](docs/offensive-vaccine.md) |
| Release history | [Changelog](CHAGELOG.md) |
| Contributing to Tecton | [Contributing](docs/contributing.md) |

---

## Contributing

First PR? [Request a vouch](https://github.com/ziacom/tecton/discussions/new?category=vouch-request)
in your own words before investing time. [Wait for approval](CONTRIBUTING.md#first-time-contributors)
before opening a PR, including a draft.

```bash
git clone https://github.com/ziacom/tecton.git
cd Tecton
make dogfood  # Full OSS UX (launcher → onboard → CLI) on local code
make dev      # Backend hot-reload (compose watch) — daily dev loop
```

→ **[Contributing guide](docs/contributing.md)**

---

## Community

Join the [Discord](https://discord.gg/TZUYsZgrRG) — ask questions, share engagement logs, discuss techniques.

---

## Disclaimer

Do not use this project on any system or network without explicit written authorization from the system owner. Unauthorized access to computer systems is illegal. You are solely responsible for your actions. The authors and contributors assume no liability for misuse.

---

## License

[Apache-2.0](LICENSE)

---

## Acknowledgements

Thanks to the maintainers and contributors of the projects Tecton builds on,
integrates, and learns from.

| Project | Role in Tecton |
|---------|--------------------|
| [REA](https://github.com/morluto/rea) and [Ghidra](https://github.com/NationalSecurityAgency/ghidra) | Optional reverse engineering workload and evidence-backed binary analysis. [Integration details](docs/features/rea-reversing.md). |
| [Deep Agents](https://github.com/langchain-ai/deepagents) and [LangGraph](https://github.com/langchain-ai/langgraph) | Agent harness, orchestration, streaming and persistent execution state. |
| [LiteLLM](https://github.com/BerriAI/litellm) | Model gateway and provider routing. |
| [insane-search](https://github.com/fivetaku/insane-search) | Upstream engine adapted for sandbox web access. [Adaptation notice](packages/tecton/tecton_sandbox/web/NOTICE.md). |
| [Playwright](https://github.com/microsoft/playwright) | Browser automation for web investigation. |
| [Caddy](https://github.com/caddyserver/caddy) and [Fluent Bit](https://github.com/fluent/fluent-bit) | Local Blue sensor ingress and log collection. [Blue Cell architecture](docs/features/blue-cell.md). |
| [Ink](https://github.com/vadimdemedes/ink), [Bubble Tea](https://github.com/charmbracelet/bubbletea) and [Huh](https://github.com/charmbracelet/huh) | Interactive CLI rendering and launcher forms. |
| [PayloadsAllTheThings](https://github.com/swisskyrepo/PayloadsAllTheThings), [h4cker](https://github.com/The-Art-of-Hacking/h4cker) and [Awesome-Hacking](https://github.com/Hack-with-Github/Awesome-Hacking) | Security knowledge and learning references. [Attribution details](THIRD_PARTY_LICENSES.md). |
| [XBOW validation benchmarks](https://github.com/XBOW-engineering/validation-benchmarks) | Evaluation tasks used by the benchmark integration. [Results and methodology](benchmark/results/README.md). |

For CLI interaction design, we also studied
[Claude Code](https://code.claude.com/docs/en/interactive-mode),
[Codex CLI](https://github.com/openai/codex) and
[Gemini CLI](https://github.com/google-gemini/gemini-cli).
The [CLI reference review](docs/cli-experience.md) records the resulting choices.

Upstream licenses and attribution notices remain applicable; see
[third-party licenses](THIRD_PARTY_LICENSES.md) and the notices alongside adapted code.
