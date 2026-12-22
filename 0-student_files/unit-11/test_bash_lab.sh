#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
IMPL="${CYBER_LAB_IMPL:-$SCRIPT_DIR/lab.sh}"
# shellcheck source=/dev/null
source "$IMPL"

C1="$(ospf_cost_from_bw 100 100)"
[[ "$C1" == "1" ]] || exit 1
C2="$(ospf_cost_from_bw 10000 1000)"
[[ "$C2" == "10" ]] || exit 1
C3="$(ospf_cost_from_bw 100 1000)"
[[ "$C3" == "1" ]] || exit 1
echo "Unit 11 Bash Lab PASSED"
