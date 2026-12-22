#!/usr/bin/env bash
set -euo pipefail

list_interactive_users() {
  # TODO: Print usernames from passwd fixture "$1" whose shell does NOT end with nologin or false
  echo "TODO: implement list_interactive_users" >&2
  return 2
}

check_sshd_hardened() {
  # TODO: Return 0 iff PermitRootLogin no and PasswordAuthentication no both appear in "$1"
  echo "TODO: implement check_sshd_hardened" >&2
  return 2
}
