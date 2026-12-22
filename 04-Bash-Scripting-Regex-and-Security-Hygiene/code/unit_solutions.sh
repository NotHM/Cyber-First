#!/usr/bin/env bash
set -euo pipefail

safe_archive_dir() {
  local src="${1:-}"
  local dst="${2:-}"
  if [[ -z "$src" || -z "$dst" || ! -d "$src" ]]; then
    return 1
  fi
  mkdir -p "$dst"
  cp -R "$src"/. "$dst"/
}

extract_failed_ips() {
  local logfile="$1"
  grep "Failed password" "$logfile" | grep -Eo '([0-9]{1,3}\.){3}[0-9]{1,3}' | sort -u
}
