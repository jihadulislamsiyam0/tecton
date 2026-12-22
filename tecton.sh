#!/usr/bin/env bash
# One-command launcher for the full local Tecton stack.
set -euo pipefail

ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT"

usage() {
  cat <<'EOF'
Usage: ./tecton.sh [command]

Commands:
  full, dogfood   Build the launcher + local :dev images and run the full
                  Tecton onboarding/launch flow (default).
  smoke           Build and start the compose stack without the launcher wizard.
  status          Show the running compose services.
  stop            Stop the local Tecton services.
  clean           Stop services and remove local volumes/images.
  help            Show this help.

Environment:
  TECTON_STARTUP_TIMEOUT_SECONDS   Startup wait timeout for smoke (default 600).
EOF
}

require_command() {
  if ! command -v "$1" >/dev/null 2>&1; then
    echo "[tecton] Missing required command: $1" >&2
    exit 1
  fi
}

preflight() {
  require_command docker
  require_command make
  if ! docker info >/dev/null 2>&1; then
    echo "[tecton] Docker daemon is not reachable. Start Docker and retry." >&2
    exit 1
  fi
  if ! docker compose version >/dev/null 2>&1; then
    echo "[tecton] Docker Compose v2 is required." >&2
    exit 1
  fi
}

case "${1:-full}" in
  full|dogfood)
    shift || true
    preflight
    require_command go
    echo "[tecton] Building the Tecton launcher and local images (tag :dev)."
    echo "[tecton] The first launch opens the interactive onboard wizard."
    exec make dogfood "$@"
    ;;
  smoke)
    shift || true
    preflight
    exec make smoke "$@"
    ;;
  status)
    shift || true
    exec make status "$@"
    ;;
  stop)
    shift || true
    if [ -x "$ROOT/clients/launcher/bin/tecton" ] && [ -d "$ROOT/.dogfood" ]; then
      TECTON_VERSION=dev TECTON_HOME="$ROOT/.dogfood" \
        "$ROOT/clients/launcher/bin/tecton" stop "$@"
    else
      docker compose down --remove-orphans "$@"
    fi
    ;;
  clean)
    shift || true
    exec make clean "$@"
    ;;
  help|-h|--help)
    usage
    ;;
  *)
    echo "[tecton] Unknown command: $1" >&2
    usage >&2
    exit 2
    ;;
esac
