#!/usr/bin/env bash
set -euo pipefail

audit_protocol_policy() {
  local cfg="$1"
  if grep -Eq '\b(FTP|TELNET|HTTP|SSLv3|TLSv1\.0)\b' "$cfg"; then
    return 1
  fi
  return 0
}
