<p align="center">
  <img src="assets/tecton-banner.svg" alt="Tecton - 자율 공격형 보안 플랫폼" width="100%">
</p>

<p align="center">
  <strong>Tecton은 승인된 레드팀 인게이지먼트를 위한 오픈소스 자율 공격형 보안 플랫폼입니다.</strong>
</p>

<p align="center">
  <a href="README.md">English</a>
  · <a href="README_KO.md">한국어</a>
  · <a href="https://github.com/jihadulislamsiyam0/tecton">저장소</a>
</p>

<p align="center">
  <a href="https://github.com/jihadulislamsiyam0/tecton/stargazers"><img src="https://img.shields.io/github/stars/jihadulislamsiyam0/tecton?style=for-the-badge&amp;logo=github&amp;label=Stars" alt="GitHub stars"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-Apache_2.0-blue?style=for-the-badge" alt="Apache 2.0 license"></a>
</p>

> [!IMPORTANT]
> Tecton은 현재 Rust로 이전 중입니다. 소스 실행과 Docker Compose 스택이
> 현재 공개된 가장 완전한 에디션이며, Rust 런타임과 데스크톱 셸은 별도의
> 개발 상태로 관리됩니다.

## 에디션 상태

| 에디션 | 상태 | 제공 기능 |
| --- | --- | --- |
| **소스 에디션** | 사용 가능 | Docker Compose, 터미널 CLI, 온보딩, 에이전트, 샌드박스 |
| **Rust 런타임** | 이전 진행 중 | Quantum Agent, 네이티브 스캐너, 네이티브 웹 페처 |
| **데스크톱 에디션** | 개발 중 | `clients/desktop`의 Tauri 셸이며 공개 인스톨러는 아직 없습니다 |
| **모바일 에디션** | 계획됨 | 공개 소스 또는 인스톨러 없음 |

## Tecton이 하는 일

- 운영자가 승인한 규칙과 목표에 따라 인게이지먼트를 계획하고 실행합니다.
- 정찰, 익스플로잇, 권한 상승, 횡이동, 보고까지 공격 체인을 추적합니다.
- `msfconsole`, `sliver-client`, `evil-winrm`처럼 프롬프트가 필요한 도구를
  영구 tmux 세션에서 실행합니다.
- 정찰, 취약점 연구, 익스플로잇, 클라우드, AD, 리버싱, 분석 전문 에이전트를
  사용합니다.
- 관리망과 Kali 샌드박스망을 분리합니다.
- 발견 사항과 공격 문맥을 작업 저장소와 지식 그래프에 보존합니다.
- 자격증명 기반 폴백과 에이전트별 모델 티어를 지원합니다.

## 소스에서 시작하기

### 사전 요구사항

- Docker 및 Docker Compose v2
- Git
- macOS, Linux 또는 WSL2
- 대상 소유자의 명시적인 승인과 규칙 문서

```bash
git clone https://github.com/jihadulislamsiyam0/tecton.git
cd tecton
./tecton.sh
```

주요 명령:

```bash
./tecton.sh smoke
./tecton.sh status
./tecton.sh stop
./tecton.sh clean
```

소스 실행은 온보딩과 터미널 CLI를 시작하기 전에 로컬 이미지와 Compose
서비스를 준비합니다.

## Rust 이전

네이티브 Rust 코드는 `runtime/` 아래에 있습니다.

- `runtime/quantum-agent` - Quantum Agent 런타임과 OPPLAN, 작업 저장소,
  Evidence, 보고, 연구 및 워크플로 지원
- `runtime/sandbox-scanner` - 네이티브 Rust 스캐너
- `runtime/sandbox-web` - WAF 감지를 포함한 네이티브 웹 페처

데스크톱 셸은 `clients/desktop/src-tauri`에 있고, Python 프레임워크와 SDK는
이전 동등성 게이트가 완료될 때까지 `packages/`에 남아 있습니다.

- [Rust 이전 로드맵](docs/architecture/rust-migration-roadmap.md)
- [Rust v3 동등성 기록](docs/v3-parity.md)

## 터미널 명령

| 명령 | 용도 |
| --- | --- |
| `/help` | 명령과 단축키 표시 |
| `/model` | 모델 프로필 선택 |
| `/status` | 세션 및 연결 상태 확인 |
| `/plan` | 선택적 Plan 모드 |
| `/mode red` | 공격형 작업 |
| `/mode blue` | 방어형 조사 |
| `/sessions` | 저장된 대화 목록 |
| `/resume` | 중단된 작업 재개 |
| `/new` | 새 대화 시작 |
| `/quit` | CLI 종료 |

자세한 사용법은 [CLI 레퍼런스](docs/cli-reference.md)를 참고하세요.

## 코딩 에이전트 연동

Tecton을 시작한 뒤 Claude Code 또는 Codex에 MCP 서버를 등록할 수 있습니다.

```bash
claude mcp add --scope user tecton -- tecton mcp serve
codex mcp add tecton -- tecton mcp serve
tecton skill install
```

[외부 에이전트 연동 가이드](docs/integrations/external-agents.md)를 참고하세요.

## 라이브러리 연동

```bash
pip install tecton
pip install "tecton[neo4j]"
```

SDK는 에이전트 팩토리, 미들웨어, 도구, 플러그인과 스킬을 제공합니다.
실행에는 Tecton 서비스 또는 호환 가능한 로컬 엔드포인트가 필요합니다.
자세한 내용은 [라이브러리 사용 가이드](docs/library-usage.md)를 참고하세요.

## 아키텍처

<p align="center">
  <img src="assets/tecton_infra.svg" alt="Tecton 관리망과 샌드박스 아키텍처" width="680">
</p>

Tecton은 관리망과 운영 샌드박스를 분리합니다.

- `tecton-net`: LiteLLM, PostgreSQL, Neo4j, LangGraph, Skillogy 등 관리 서비스
- `sandbox-net`: Kali 샌드박스와 승인된 대상 환경
- BloodHound CE, Sliver C2, REA/Ghidra 같은 전문 워크로드는 필요할 때 시작
- Neo4j는 두 환경에서 발견 사항을 함께 보존

자세한 내용은 [아키텍처](docs/architecture.md)와
[인게이지먼트 워크플로](docs/engagement-workflow.md)를 참고하세요.

## 모델

Tecton은 사용 가능한 자격증명을 기준으로 1차 및 폴백 모델 체인을 구성합니다.

| 프로필 | 에이전트 티어 | 용도 |
| --- | --- | --- |
| `eco` | 핵심 에이전트는 높은 티어, 보조 에이전트는 낮은 티어 | 일반 운영 |
| `max` | 모든 에이전트에 높은 티어 | 고가치 인게이지먼트 |
| `test` | 모든 에이전트에 낮은 티어 | 개발 및 CI |

`tecton onboard`로 프로바이더와 자격증명을 설정할 수 있습니다.
[모델 레퍼런스](docs/models.md)를 참고하세요.

## 벤치마크

XBOW 검증 벤치마크의 공개 결과는 다음과 같습니다.

| 난이도 | 통과율 |
| --- | --- |
| Level 1 | 45 / 45 (100%) |
| Level 2 | 50 / 51 (98.0%) |
| Level 3 | 7 / 8 (87.5%) |
| 전체 | 102 / 104 (98.08%) |

자세한 결과는 [벤치마크 결과](benchmark/results/README.md),
[비교 문서](docs/benchmark-comparison.md), [벤치마크 안내](benchmark/README.md)를
참고하세요.

## 문서

- [시작하기](docs/getting-started.md)
- [전체 설정 가이드](docs/setup-guide.md)
- [CLI 레퍼런스](docs/cli-reference.md)
- [에이전트 목록](docs/agents.md)
- [아키텍처](docs/architecture.md)
- [스킬 시스템](docs/skills.md)
- [확장 계약](docs/design/extension-contract.md)
- [기여 가이드](docs/contributing.md)
- [문서 목록](docs/README.md)

## 기여

```bash
git clone https://github.com/jihadulislamsiyam0/tecton.git
cd tecton
make dogfood
make dev
```

변경 전 [CONTRIBUTING.md](CONTRIBUTING.md)와
[기여 가이드](docs/contributing.md)를 확인하세요.

## 안전 및 승인

Tecton은 대상 소유자의 명시적인 승인과 적용 가능한 규칙 범위 안에서만 사용해야
합니다. 모든 인게이지먼트의 규칙과 승인 범위를 유지하세요.

소프트웨어 사용에 대한 책임은 사용자에게 있으며, 작성자와 기여자는 오용에 대한
책임을 지지 않습니다.

## 라이선스

[Apache-2.0](LICENSE) 라이선스를 따릅니다. 서드파티 라이선스 고지는
[THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md)에 별도로 기록되어 있습니다.
