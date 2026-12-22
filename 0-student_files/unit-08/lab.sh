#!/usr/bin/env bash
set -euo pipefail

diagnose_ip_dhcp() {
  # TODO: Print "APIPA_DHCP_FAIL" if $1 starts with 169.254., "LOOPBACK" if 127., else "OK"
  echo "TODO: implement diagnose_ip_dhcp" >&2
  return 2
}

lookup_well_known_proto() {
  # TODO: Map 22->SSH/TCP, 53->DNS/UDP-TCP, 443->HTTPS/TCP, else UNKNOWN
  echo "TODO: implement lookup_well_known_proto" >&2
  return 2
}
