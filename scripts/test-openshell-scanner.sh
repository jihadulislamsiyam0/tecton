#!/usr/bin/env bash
set -euo pipefail

: "${TECTON_OPENSHELL_ENDPOINT:?set TECTON_OPENSHELL_ENDPOINT}"
: "${TECTON_OPENSHELL_IMAGE:?set TECTON_OPENSHELL_IMAGE}"

repo_root=$(git rev-parse --show-toplevel)
exec bash "$repo_root/scripts/dev-rust.sh" --focused test \
    -p tecton-quantum-runtime \
    sandbox_scanner::tests::live_openshell_scanner_graph \
    --lib -- --ignored --exact
