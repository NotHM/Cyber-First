#!/usr/bin/env bash
set -euo pipefail

archive_and_verify() {
  local src_dir="$1"
  local out_tgz="$2"
  tar -czf "$out_tgz" -C "$src_dir" .
  tar -tzf "$out_tgz" | wc -l | tr -d ' '
}

check_selinux_context() {
  local ctx="$1"
  [[ "$ctx" == *":httpd_sys_content_t:"* ]]
}
