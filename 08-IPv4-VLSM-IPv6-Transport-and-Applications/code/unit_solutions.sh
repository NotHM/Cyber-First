#!/usr/bin/env bash
set -euo pipefail

diagnose_ip_dhcp() {
  local ip="$1"
  case "$ip" in
    169.254.*) echo "APIPA_DHCP_FAIL" ;;
    127.*)     echo "LOOPBACK" ;;
    *)         echo "OK" ;;
  esac
}

lookup_well_known_proto() {
  local port="$1"
  case "$port" in
    22)  echo "SSH/TCP" ;;
    53)  echo "DNS/UDP-TCP" ;;
    443) echo "HTTPS/TCP" ;;
    *)   echo "UNKNOWN" ;;
  esac
}
