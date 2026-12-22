#!/usr/bin/env bash
set -euo pipefail

audit_wlan_profile() {
  local profile="$1"
  grep -q '^security=WPA3-SAE$' "$profile" && grep -q '^wps=disabled$' "$profile"
}
