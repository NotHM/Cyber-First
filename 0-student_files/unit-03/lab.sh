#!/usr/bin/env bash
set -euo pipefail

harden_workspace_perms() {
  # TODO: In directory "$1": chmod 0700 secret.sh, chmod 0640 app.conf, chmod 0750 shared_dir, chmod 1777 tmp_drop
  echo "TODO: implement harden_workspace_perms" >&2
  return 2
}

filter_auth_failures() {
  # TODO: Pipeline grep "AUTH_FAIL" "$1" | awk '{print $3}' | sort | uniq -c | sort -nr | awk '{print $2 ":" $1}'
  echo "TODO: implement filter_auth_failures" >&2
  return 2
}
