#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
IMPL="${CYBER_LAB_IMPL:-$SCRIPT_DIR/lab.sh}"
# shellcheck source=/dev/null
source "$IMPL"

TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

cat <<'EOF' > "$TMP_DIR/audit.txt"
SSH_HARDEN:PASS
SELINUX_ENFORCING:PASS
S3_ENCRYPTION:FAIL
EOF

SUMMARY="$(generate_exec_summary "$TMP_DIR/audit.txt")"
[[ "$SUMMARY" == "PASS=2 FAIL=1" ]] || exit 1
echo "Unit 16 Bash Lab PASSED"
