#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

"$ROOT_DIR/scripts/validate.sh"
"$ROOT_DIR/tests/boot/check_iso.sh"
"$ROOT_DIR/tests/security/check_security.sh"
"$ROOT_DIR/tests/performance/bench_host.sh"
