#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
IMPL="${CYBER_LAB_IMPL:-$SCRIPT_DIR/lab.sh}"
# shellcheck source=/dev/null
source "$IMPL"

TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

OUT_BYTES="$(byte_summary 2097152)"
[[ "$OUT_BYTES" == "2097152 B = 2048 KiB (2 MiB)" ]]

cat <<'EOF' > "$TMP_DIR/disks.txt"
nvme0n1:2:PASS
sda:4:FAIL
sdb:4:WARN
EOF

FAILING="$(audit_storage_manifest "$TMP_DIR/disks.txt" | tr '\n' ',')"
[[ "$FAILING" == "sda,sdb," ]]

safety_gate "ESD_OK" "AC_OFF" "EPA_OK"
if safety_gate "NO_ESD" "AC_OFF" "EPA_OK"; then
  echo "Expected safety_gate to reject missing ESD" >&2
  exit 1
fi
echo "Unit 01 Bash Lab PASSED"
