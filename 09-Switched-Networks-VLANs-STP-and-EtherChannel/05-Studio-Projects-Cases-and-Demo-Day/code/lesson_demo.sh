#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 09 Bash Demo] Trunk Native VLAN Sanity Check"
N1=99; N2=99
[[ "$N1" == "$N2" && "$N1" != "1" ]] && echo "Trunk Native VLAN Safe ($N1)"
