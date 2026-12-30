#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

required_files=(
  "VERSION"
  ".gitignore"
  "README.md"
  "LICENSE"
  "config/auto/config"
  "config/includes.chroot/etc/nftables.conf"
  "config/includes.chroot/usr/local/bin/afri-personalize"
  "branding/logo/afri-logo.svg"
  "applications/afri-control/afri_control/collector.py"
)

for rel in "${required_files[@]}"; do
  [[ -f "$ROOT_DIR/$rel" ]] || { echo "MISSING: $rel" >&2; exit 1; }
done

for sh_file in \
  "$ROOT_DIR/config/auto/config" \
  "$ROOT_DIR"/config/hooks/live/*.chroot \
  "$ROOT_DIR"/scripts/*.sh \
  "$ROOT_DIR"/tests/*/*.sh; do
  bash -n "$sh_file"
done

echo "Validation passed."
