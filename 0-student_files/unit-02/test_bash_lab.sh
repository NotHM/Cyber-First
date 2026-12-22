#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
IMPL="${CYBER_LAB_IMPL:-$SCRIPT_DIR/lab.sh}"
# shellcheck source=/dev/null
source "$IMPL"

TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

cat <<'EOF' > "$TMP_DIR/os-release"
NAME="Red Hat Enterprise Linux"
ID="rhel"
VERSION_ID="9.4"
EOF

OS_ID="$(extract_os_id "$TMP_DIR/os-release")"
if [[ "$OS_ID" != "rhel" ]]; then
  exit 1
fi
verify_backup_321 3 2 1
if verify_backup_321 2 2 1; then
  exit 1
fi
echo "Unit 02 Bash Lab PASSED"
