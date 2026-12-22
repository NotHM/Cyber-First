#!/usr/bin/env bash
set -euo pipefail

audit_snmp_config() {
  # TODO: Return 0 iff "$1" uses SNMPv3 authPriv and contains NO "public" or "private" v1/v2c community strings
  echo "TODO: implement audit_snmp_config" >&2
  return 2
}
