#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
IMPL="${CYBER_LAB_IMPL:-$SCRIPT_DIR/lab.sh}"
# shellcheck source=/dev/null
source "$IMPL"

TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

mkdir -p "$TMP_DIR/logs"
echo "ok" > "$TMP_DIR/logs/sys.log"
COUNT="$(archive_and_verify "$TMP_DIR/logs" "$TMP_DIR/logs.tar.gz")"
[[ -f "$TMP_DIR/logs.tar.gz" && "$COUNT" -ge 1 ]]

check_selinux_context "system_u:object_r:httpd_sys_content_t:s0"
if check_selinux_context "unconfined_u:object_r:user_home_t:s0"; then
  exit 1
fi
echo "Unit 06 Bash Lab PASSED"
