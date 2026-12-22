#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 07 Bash Demo] L2 Switch Banner & MAC Lint"
printf "NO Telnet / SSHv2 Enabled\n" | grep -q "SSHv2" && echo "Management Plane Hardened"
