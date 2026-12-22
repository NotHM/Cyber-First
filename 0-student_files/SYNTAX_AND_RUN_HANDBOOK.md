# Plain-English Bash, Python 3, Subnetting & ACL Syntax Handbook

Never stare at a mystery symbol or cryptic terminal error! Use this quick-reference lookup across all 16 units:

---

## 1. Essential Bash & POSIX CLI Patterns
- `#!/usr/bin/env bash` — Portable shebang telling Linux/macOS to run the script with Bash.
- `set -euo pipefail` — Strict safety header: `-e` stops on non-zero errors, `-u` catches unset `$VAR` typos, `-o pipefail` catches failed commands inside pipes (`cmd1 | cmd2`).
- `"$VAR"` — Always double-quote variable expansions so spaces in filenames (`"my log.txt"`) never split into multiple arguments.
- `chmod 750 script.sh` — Owner `rwx` (`4+2+1=7`), Group `r-x` (`4+0+1=5`), Others `---` (`0`).
- `4xxx` (`setuid`), `2xxx` (`setgid`), `1xxx` (`sticky bit` like `/tmp` = `1777`).
- `cmd > out.txt 2>&1` — Redirect **stdout** (FD `1`) to `out.txt`, then send **stderr** (FD `2`) to the same destination.
- `grep -E 'pattern' file` — Extended Regular Expressions (`+`, `?`, `|`, `()`, `{m,n}`).
- `awk -F: '$3 >= 1000 {print $1}' /etc/passwd` — Split fields on `:` and print usernames with UID `>= 1000`.
- `bash -n script.sh` — Syntax check without running anything; `bash -x script.sh` — trace every executed line.

---

## 2. Python 3 Security & Networking Standard Library Cheat Sheet
- `ipaddress.ip_network("192.168.10.99/26", strict=False)` — Automatically masks host bits down to `.64/26`, exposes `.network_address`, `.broadcast_address`, `.netmask`, `.hostmask`, `.hosts()`.
- `hashlib.pbkdf2_hmac("sha256", pwd.encode(), salt, 100_000)` — Standard salted key derivation (never store raw SHA-256 or MD5 passwords!).
- `hmac.compare_digest(a, b)` — Constant-time equality stopping timing side-channel leaks.
- `re.fullmatch(pattern, value)` — Anchors the entire string (avoids partial regex bypass bugs!).
- `unittest.TestCase` (`self.assertEqual`, `self.assertRaises`, `self.assertTrue`) — Built-in test framework powering `tools/grade.py`.
