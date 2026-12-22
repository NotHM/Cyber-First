#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 04 Bash Demo] Strict Unofficial Mode + Regex"
line="192.168.10.25"
[[ "$line" =~ ^[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+$ ]] && echo "Valid IPv4 pattern: $line"
