#!/usr/bin/env bash
set -euo pipefail

tag=${GITHUB_REF_NAME:?}
version=${tag#v}
# Stamp the entire workspace so uv resolves the three distributions in lockstep.
sed -i 's/^version = "[^"]*"/version = "'"$version"'"/' \
    pyproject.toml \
    packages/tecton-core/pyproject.toml \
    packages/tecton/pyproject.toml \
    packages/tecton-sdk/pyproject.toml
sed -i 's/"tecton-core"/"tecton-core=='"$version"'"/' \
    packages/tecton/pyproject.toml \
    packages/tecton-sdk/pyproject.toml
sed -i 's/"tecton"/"tecton=='"$version"'"/' \
    packages/tecton-sdk/pyproject.toml
