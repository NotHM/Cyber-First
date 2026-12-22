#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
IMPL="${CYBER_LAB_IMPL:-$SCRIPT_DIR/lab.sh}"
# shellcheck source=/dev/null
source "$IMPL"

TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

printf "native=99\n" > "$TMP_DIR/sw1.cfg"
printf "native=99\n" > "$TMP_DIR/sw2.cfg"
printf "native=1\n" > "$TMP_DIR/sw_default.cfg"

check_trunk_native_match "$TMP_DIR/sw1.cfg" "$TMP_DIR/sw2.cfg"
if check_trunk_native_match "$TMP_DIR/sw1.cfg" "$TMP_DIR/sw_default.cfg"; then
  exit 1
fi
echo "Unit 09 Bash Lab PASSED"
