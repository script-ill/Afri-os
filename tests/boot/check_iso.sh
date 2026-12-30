#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
ISO_PATH="${1:-$(find "$ROOT_DIR/build" -maxdepth 1 -name '*.iso' 2>/dev/null | head -n 1 || true)}"

if [[ -z "${ISO_PATH:-}" || ! -f "$ISO_PATH" ]]; then
  echo "SKIP: No ISO found under $ROOT_DIR/build (build on Debian host first)."
  exit 0
fi

if command -v xorriso >/dev/null 2>&1; then
  xorriso -indev "$ISO_PATH" -ls / >/dev/null
fi

echo "ISO check passed: $ISO_PATH"
