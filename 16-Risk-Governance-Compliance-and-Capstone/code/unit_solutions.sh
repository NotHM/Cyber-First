#!/usr/bin/env bash
set -euo pipefail

generate_exec_summary() {
  local report="$1"
  local pass_cnt fail_cnt
  pass_cnt="$(grep -c ':PASS$' "$report" || true)"
  fail_cnt="$(grep -c ':FAIL$' "$report" || true)"
  printf "PASS=%s FAIL=%s\n" "$pass_cnt" "$fail_cnt"
}
