#!/usr/bin/env bash
set -euo pipefail

ospf_cost_from_bw() {
  local ref_mbps="$1"
  local link_mbps="$2"
  local cost=$(( ref_mbps / link_mbps ))
  if [[ "$cost" -lt 1 ]]; then
    cost=1
  fi
  echo "$cost"
}
