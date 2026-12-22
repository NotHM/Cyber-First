#!/usr/bin/env bash
set -euo pipefail

byte_summary() {
  local bytes="$1"
  local kib=$(( bytes / 1024 ))
  local mib=$(( bytes / 1048576 ))
  printf "%s B = %s KiB (%s MiB)\n" "$bytes" "$kib" "$mib"
}

audit_storage_manifest() {
  local manifest="$1"
  awk -F: '$3 != "PASS" {print $1}' "$manifest"
}

safety_gate() {
  local esd="${1:-}"
  local ac="${2:-}"
  local epa="${3:-}"
  if [[ "$esd" == "ESD_OK" && "$ac" == "AC_OFF" && "$epa" == "EPA_OK" ]]; then
    return 0
  fi
  return 1
}
