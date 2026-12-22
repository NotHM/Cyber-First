#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
IMPL="${CYBER_LAB_IMPL:-$SCRIPT_DIR/lab.sh}"
# shellcheck source=/dev/null
source "$IMPL"

TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

printf "snmp-server group OPS v3 authPriv\n" > "$TMP_DIR/snmp_ok.cfg"
printf "snmp-server community public RO\n" > "$TMP_DIR/snmp_bad.cfg"

audit_snmp_config "$TMP_DIR/snmp_ok.cfg"
if audit_snmp_config "$TMP_DIR/snmp_bad.cfg"; then
  exit 1
fi
echo "Unit 12 Bash Lab PASSED"
