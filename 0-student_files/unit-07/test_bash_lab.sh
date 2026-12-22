#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
IMPL="${CYBER_LAB_IMPL:-$SCRIPT_DIR/lab.sh}"
# shellcheck source=/dev/null
source "$IMPL"

OUI="$(extract_mac_oui "aa:1b:2c:99:88:77")"
[[ "$OUI" == "AA:1B:2C" ]] || exit 1
M1="$(select_fiber_medium 80)"
[[ "$M1" == "CAT6A" ]] || exit 1
M2="$(select_fiber_medium 300)"
[[ "$M2" == "MMF" ]] || exit 1
M3="$(select_fiber_medium 2000)"
[[ "$M3" == "SMF" ]] || exit 1
echo "Unit 07 Bash Lab PASSED"
