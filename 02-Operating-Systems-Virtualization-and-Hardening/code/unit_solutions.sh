#!/usr/bin/env bash
set -euo pipefail

extract_os_id() {
  local file="$1"
  awk -F= '$1 == "ID" {gsub(/"/, "", $2); print $2}' "$file"
}

verify_backup_321() {
  local copies="$1"
  local media="$2"
  local offsite="$3"
  if [[ "$copies" -ge 3 && "$media" -ge 2 && "$offsite" -ge 1 ]]; then
    return 0
  fi
  return 1
}
