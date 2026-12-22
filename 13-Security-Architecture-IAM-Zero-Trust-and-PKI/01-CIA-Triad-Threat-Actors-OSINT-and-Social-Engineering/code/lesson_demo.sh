#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 13 Bash Demo] TLS Modern Cipher Audit"
printf "TLSv1.3 AES-GCM-SHA256\n" | grep -qE "TLSv1\.(2|3)" && echo "TLS Modern Policy OK"
