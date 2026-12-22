#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 11 Bash Demo] OSPF Passive-Default Check"
printf "passive-interface default\nrouter-id 1.1.1.1\n" | grep -q "passive-interface default" && echo "OSPF Edge Safe"
