#!/usr/bin/env bash
set -euo pipefail

check_trunk_native_match() {
  local f1="$1"
  local f2="$2"
  local n1 n2
  n1="$(awk -F= '$1=="native"{print $2}' "$f1")"
  n2="$(awk -F= '$1=="native"{print $2}' "$f2")"
  [[ -n "$n1" && "$n1" == "$n2" && "$n1" != "1" ]]
}
