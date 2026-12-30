#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
BUILD_DIR="${BUILD_DIR:-$ROOT_DIR/build}"

"$ROOT_DIR/scripts/validate.sh"

command -v lb >/dev/null 2>&1 || {
  echo "live-build (lb) is required on the Debian build host." >&2
  exit 1
}

mkdir -p "$BUILD_DIR"
rm -rf "$BUILD_DIR/config"
cp -r "$ROOT_DIR/config" "$BUILD_DIR/config"

pushd "$BUILD_DIR" >/dev/null
lb config
sudo lb build 2>&1 | tee "$ROOT_DIR/build.log"
sha256sum ./*.iso > "$ROOT_DIR/SHA256SUMS" || true
popd >/dev/null
