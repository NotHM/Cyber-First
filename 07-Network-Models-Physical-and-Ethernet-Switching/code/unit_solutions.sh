#!/usr/bin/env bash
set -euo pipefail

extract_mac_oui() {
  local mac="$1"
  echo "$mac" | cut -d: -f1-3 | tr '[:lower:]' '[:upper:]'
}

select_fiber_medium() {
  local dist="$1"
  if [[ "$dist" -gt 550 ]]; then
    echo "SMF"
  elif [[ "$dist" -gt 100 ]]; then
    echo "MMF"
  else
    echo "CAT6A"
  fi
}
