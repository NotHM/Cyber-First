#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
IMPL="${CYBER_LAB_IMPL:-$SCRIPT_DIR/lab.sh}"
# shellcheck source=/dev/null
source "$IMPL"

TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

printf "SFTP\nTLSv1.3\nLDAPS\n" > "$TMP_DIR/ok.txt"
printf "TELNET\nTLSv1.3\n" > "$TMP_DIR/bad.txt"

audit_protocol_policy "$TMP_DIR/ok.txt"
if audit_protocol_policy "$TMP_DIR/bad.txt"; then
  exit 1
fi
echo "Unit 13 Bash Lab PASSED"
