#!/usr/bin/env bash
# One command from a clean checkout to a working environment: the locked
# dependencies with every extra, then the git hooks.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
if ! command -v uv >/dev/null 2>&1; then
  echo "uv is required: https://docs.astral.sh/uv/getting-started/installation/" >&2
  exit 1
fi
uv sync --locked --all-extras
uvx pre-commit install --hook-type pre-commit --hook-type pre-push
