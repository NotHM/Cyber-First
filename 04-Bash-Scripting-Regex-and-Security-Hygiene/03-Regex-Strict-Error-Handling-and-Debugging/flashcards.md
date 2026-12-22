# Lesson 4.3 Flashcards — BRE/ERE Regular Expressions, `set -euo pipefail`, `trap`, `set -x` & Security Hygiene

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| File Tests `-f`, `-d`, `-e`, `-r`, `-x` | `-f` regular file, `-d` directory, `-e` exists, `-r` readable, `-x` executable. | L1 Remember | `Shell-Bash` | Operators |
| Numeric vs String Comparison in `[[` | `-eq/-ne/-lt/-gt` compare integers; `==/!=/</>` compare strings lexicographically. | L2 Understand | `Shell-Bash` | Operators |
| `local` Keyword Inside Functions | Scopes variables strictly to the function rather than mutating global state accidentally. | L2 Understand | `Shell-Bash` | Functions |
| Indexed vs Associative Array | `arr=(a b)` uses integer indices; `declare -A map` (Bash 4+) uses string keys. | L2 Understand | `Shell-Bash` | Data Types |
| Here Document `<<'EOF'` vs Here String `<<<` | Quoted `<<'EOF'` prevents variable expansion inside multi-line blocks; `<<< "$var"` feeds one string on stdin. | L2 Understand | `Shell-Bash` | Input/Output |
| BRE vs ERE Regex (`grep` vs `grep -E`) | ERE enables `+`, `?`, `|`, `()` without backslash escaping required in Basic Regex. | L2 Understand | `Shell-Bash` | Regex |
| Regex Anchors `^` and `$` | `^` anchors match start of string/line; `$` anchors end—prevents partial bypasses. | L2 Understand | `Shell-Bash` | Regex |
| `source script.sh` vs `./script.sh` | `source` runs in the CURRENT shell (modifying its vars/cwd); `./script.sh` runs in a subshell. | L2 Understand | `Shell-Bash` | Execution |
