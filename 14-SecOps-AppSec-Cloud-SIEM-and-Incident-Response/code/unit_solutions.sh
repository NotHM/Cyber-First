#!/usr/bin/env bash
set -euo pipefail

seal_forensic_evidence() {
  local artifact="$1"
  local manifest="$2"
  local h
  if command -v sha256sum >/dev/null 2>&1; then
    h="$(sha256sum "$artifact" | awk '{print $1}')"
  else
    h="$(shasum -a 256 "$artifact" | awk '{print $1}')"
  fi
  printf "%s  %s\n" "$h" "$(basename "$artifact")" > "$manifest"
}
