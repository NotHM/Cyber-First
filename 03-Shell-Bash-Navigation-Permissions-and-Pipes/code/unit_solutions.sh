#!/usr/bin/env bash
set -euo pipefail

harden_workspace_perms() {
  local dir="$1"
  chmod 0700 "$dir/secret.sh"
  chmod 0640 "$dir/app.conf"
  chmod 0750 "$dir/shared_dir"
  chmod 1777 "$dir/tmp_drop"
}

filter_auth_failures() {
  local logfile="$1"
  grep "AUTH_FAIL" "$logfile" | awk '{print $3}' | sort | uniq -c | sort -nr | awk '{print $2 ":" $1}'
}
