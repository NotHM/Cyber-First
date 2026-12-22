#!/usr/bin/env bash
set -euo pipefail

safe_archive_dir() {
  # TODO: Copy files from $1 to $2 safely using quoted vars; fail if $1 missing
  echo "TODO: implement safe_archive_dir" >&2
  return 2
}

extract_failed_ips() {
  # TODO: Use grep -Eo with IPv4 regex on lines matching "Failed password" from "$1" sorted unique
  echo "TODO: implement extract_failed_ips" >&2
  return 2
}
