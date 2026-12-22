#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
IMPL="${CYBER_LAB_IMPL:-$SCRIPT_DIR/lab.sh}"
# shellcheck source=/dev/null
source "$IMPL"

TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

touch "$TMP_DIR/secret.sh" "$TMP_DIR/app.conf"
mkdir -p "$TMP_DIR/shared_dir" "$TMP_DIR/tmp_drop"
chmod 777 "$TMP_DIR/secret.sh" "$TMP_DIR/app.conf"

harden_workspace_perms "$TMP_DIR"
python3 - "$TMP_DIR" <<'PY'
import os, stat, sys
d = sys.argv[1]
assert stat.S_IMODE(os.stat(f"{d}/secret.sh").st_mode) == 0o700
assert stat.S_IMODE(os.stat(f"{d}/app.conf").st_mode) == 0o640
assert stat.S_IMODE(os.stat(f"{d}/shared_dir").st_mode) == 0o750
assert stat.S_IMODE(os.stat(f"{d}/tmp_drop").st_mode) == 0o1777
PY

cat <<'EOF' > "$TMP_DIR/auth.log"
10:00 AUTH_FAIL 203.0.113.50
10:01 AUTH_OK 192.0.2.10
10:02 AUTH_FAIL 203.0.113.50
10:03 AUTH_FAIL 198.51.100.12
EOF

RES="$(filter_auth_failures "$TMP_DIR/auth.log" | tr '\n' ',')"
[[ "$RES" == "203.0.113.50:2,198.51.100.12:1," ]]
echo "Unit 03 Bash Lab PASSED"
