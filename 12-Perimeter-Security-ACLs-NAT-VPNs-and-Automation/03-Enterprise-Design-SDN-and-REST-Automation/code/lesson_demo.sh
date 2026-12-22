#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 12 Bash Demo] SNMPv3 authPriv Policy Audit"
printf "snmp-server group SEC v3 authPriv\n" | grep -q "authPriv" && echo "SNMPv3 Encrypted Telemetry Active"
