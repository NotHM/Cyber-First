#!/usr/bin/env bash
set -euo pipefail

byte_summary() {
  # TODO: Print "<bytes> B = <kib> KiB (<mib> MiB)" using integer floor division
  echo "TODO: implement byte_summary" >&2
  return 2
}

audit_storage_manifest() {
  # TODO: Read colon-delimited lines "disk:tb:smart_status" from "$1" and print failing disk names
  echo "TODO: implement audit_storage_manifest" >&2
  return 2
}

safety_gate() {
  # TODO: Return 0 only if $1=="ESD_OK" and $2=="AC_OFF" and $3=="EPA_OK"
  echo "TODO: implement safety_gate" >&2
  return 2
}
