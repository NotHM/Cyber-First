#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
IMPL="${CYBER_LAB_IMPL:-$SCRIPT_DIR/lab.sh}"
# shellcheck source=/dev/null
source "$IMPL"

TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

mkdir -p "$TMP_DIR/src with spaces"
echo "ok" > "$TMP_DIR/src with spaces/report.txt"
safe_archive_dir "$TMP_DIR/src with spaces" "$TMP_DIR/backup dir"
[[ -f "$TMP_DIR/backup dir/report.txt" ]]

cat <<'EOF' > "$TMP_DIR/ssh.log"
Jan 10 Failed password for root from 203.0.113.8 port 22
Jan 10 Accepted publickey for ops from 192.0.2.4 port 22
Jan 10 Failed password for admin from 198.51.100.77 port 22
EOF

IPS="$(extract_failed_ips "$TMP_DIR/ssh.log" | tr '\n' ',')"
[[ "$IPS" == "198.51.100.77,203.0.113.8," ]]
echo "Unit 04 Bash Lab PASSED"
