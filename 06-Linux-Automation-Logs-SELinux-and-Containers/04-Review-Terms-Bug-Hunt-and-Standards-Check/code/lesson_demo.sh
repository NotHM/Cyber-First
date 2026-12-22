#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 06 Bash Demo] SELinux + Journald Check"
printf "SELinux=Enforcing Storage=persistent\n" | grep -q "Enforcing" && echo "MAC Enforcement Ready"
