#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
IMPL="${CYBER_LAB_IMPL:-$SCRIPT_DIR/lab.sh}"
# shellcheck source=/dev/null
source "$IMPL"

TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

cat <<'EOF' > "$TMP_DIR/passwd"
root:x:0:0:root:/root:/bin/bash
daemon:x:1:1:daemon:/usr/sbin:/usr/sbin/nologin
ops:x:1000:1000::/home/ops:/bin/bash
nobody:x:65534:65534::/nonexistent:/bin/false
EOF

USERS="$(list_interactive_users "$TMP_DIR/passwd" | tr '\n' ',')"
[[ "$USERS" == "ops,root," ]]

cat <<'EOF' > "$TMP_DIR/sshd_good"
PermitRootLogin no
PasswordAuthentication no
PubkeyAuthentication yes
EOF

cat <<'EOF' > "$TMP_DIR/sshd_bad"
PermitRootLogin yes
PasswordAuthentication no
EOF

check_sshd_hardened "$TMP_DIR/sshd_good"
if check_sshd_hardened "$TMP_DIR/sshd_bad"; then
  exit 1
fi
echo "Unit 05 Bash Lab PASSED"
