#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
IMPL="${CYBER_LAB_IMPL:-$SCRIPT_DIR/lab.sh}"
# shellcheck source=/dev/null
source "$IMPL"

TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

cat <<'EOF' > "$TMP_DIR/scan.txt"
Host: 10.10.20.5 Ports: 443/open/tcp//https///, 22/open/tcp//ssh///
Host: 10.10.20.6 Ports: 22/open/tcp//ssh///, 3306/closed/tcp
EOF

PORTS="$(parse_open_ports_fixture "$TMP_DIR/scan.txt" | tr '\n' ',')"
[[ "$PORTS" == "22,443," ]]
echo "Unit 15 Bash Lab PASSED"
