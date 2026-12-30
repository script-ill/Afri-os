#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
BUILD_DIR="${BUILD_DIR:-$ROOT_DIR/build}"

if [[ -d "$BUILD_DIR" ]] && command -v lb >/dev/null 2>&1; then
  (cd "$BUILD_DIR" && sudo lb clean --purge) || true
fi

rm -rf "$BUILD_DIR" "$ROOT_DIR/build.log" "$ROOT_DIR/SHA256SUMS"
echo "Clean complete."
