#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
IMPL="${CYBER_LAB_IMPL:-$SCRIPT_DIR/lab.sh}"
# shellcheck source=/dev/null
source "$IMPL"

TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

printf "ssid=CampusSecure\nsecurity=WPA3-SAE\nwps=disabled\n" > "$TMP_DIR/wlan_ok.cfg"
printf "ssid=LegacyNet\nsecurity=WEP\nwps=enabled\n" > "$TMP_DIR/wlan_bad.cfg"

audit_wlan_profile "$TMP_DIR/wlan_ok.cfg"
if audit_wlan_profile "$TMP_DIR/wlan_bad.cfg"; then
  exit 1
fi
echo "Unit 10 Bash Lab PASSED"
