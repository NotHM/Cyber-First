#!/usr/bin/env bash
set -euo pipefail

list_interactive_users() {
  local passwd_file="$1"
  awk -F: '$7 !~ /(nologin|false)$/ {print $1}' "$passwd_file" | sort
}

check_sshd_hardened() {
  local cfg="$1"
  grep -Eq '^[[:space:]]*PermitRootLogin[[:space:]]+no\b' "$cfg" && \
    grep -Eq '^[[:space:]]*PasswordAuthentication[[:space:]]+no\b' "$cfg"
}
