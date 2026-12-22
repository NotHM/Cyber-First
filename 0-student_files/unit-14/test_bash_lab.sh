#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
IMPL="${CYBER_LAB_IMPL:-$SCRIPT_DIR/lab.sh}"
# shellcheck source=/dev/null
source "$IMPL"

TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

printf "forensic disk image slice\n" > "$TMP_DIR/mem.raw"
seal_forensic_evidence "$TMP_DIR/mem.raw" "$TMP_DIR/custody.sha256"
grep -Eq '^[0-9a-f]{64}  mem\.raw$' "$TMP_DIR/custody.sha256"
echo "Unit 14 Bash Lab PASSED"
