#!/usr/bin/env bash
set -euo pipefail

archive_and_verify() {
  # TODO: Create tar.gz archive "$2" from directory "$1" and print its SHA-256 or archive entry count
  echo "TODO: implement archive_and_verify" >&2
  return 2
}

check_selinux_context() {
  # TODO: Return 0 iff "$1" contains ":httpd_sys_content_t:"
  echo "TODO: implement check_selinux_context" >&2
  return 2
}
