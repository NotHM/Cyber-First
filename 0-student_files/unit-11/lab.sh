#!/usr/bin/env bash
set -euo pipefail

ospf_cost_from_bw() {
  # TODO: Compute OSPF cost = max(1, ref_bw_mbps / link_bw_mbps) using integer division
  echo "TODO: implement ospf_cost_from_bw" >&2
  return 2
}
