#!/usr/bin/env bash
set -euo pipefail

echo "=== AFRI OS Telemetry Snapshot ==="
date -u +"%Y-%m-%dT%H:%M:%SZ"
uname -srmo
free -h || true
uptime || true
