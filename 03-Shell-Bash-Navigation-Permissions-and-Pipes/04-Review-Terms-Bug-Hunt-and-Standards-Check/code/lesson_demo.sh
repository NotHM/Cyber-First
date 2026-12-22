#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 03 Bash Demo] Pipe & Log Counting"
printf "AUTH_FAIL\nAUTH_OK\nAUTH_FAIL\n" | grep -c "^AUTH_FAIL$"
