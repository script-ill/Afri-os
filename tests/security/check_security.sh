#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
grep -q "policy drop" "$ROOT_DIR/config/includes.chroot/etc/nftables.conf"

if command -v nft >/dev/null 2>&1 && systemctl is-active --quiet nftables 2>/dev/null; then
  sudo nft list ruleset | grep -q "policy drop"
fi

echo "Security config check passed."
