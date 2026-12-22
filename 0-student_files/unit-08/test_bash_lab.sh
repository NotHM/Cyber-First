#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
IMPL="${CYBER_LAB_IMPL:-$SCRIPT_DIR/lab.sh}"
# shellcheck source=/dev/null
source "$IMPL"

D1="$(diagnose_ip_dhcp "169.254.99.4")"
[[ "$D1" == "APIPA_DHCP_FAIL" ]] || exit 1
D2="$(diagnose_ip_dhcp "127.0.0.1")"
[[ "$D2" == "LOOPBACK" ]] || exit 1
D3="$(diagnose_ip_dhcp "10.0.5.20")"
[[ "$D3" == "OK" ]] || exit 1
P1="$(lookup_well_known_proto 22)"
[[ "$P1" == "SSH/TCP" ]] || exit 1
P2="$(lookup_well_known_proto 443)"
[[ "$P2" == "HTTPS/TCP" ]] || exit 1
echo "Unit 08 Bash Lab PASSED"
