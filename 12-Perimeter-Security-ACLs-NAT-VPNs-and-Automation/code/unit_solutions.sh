#!/usr/bin/env bash
set -euo pipefail

audit_snmp_config() {
  local cfg="$1"
  if grep -Eq 'community[[:space:]]+(public|private)' "$cfg"; then
    return 1
  fi
  grep -q 'v3 authPriv' "$cfg"
}
