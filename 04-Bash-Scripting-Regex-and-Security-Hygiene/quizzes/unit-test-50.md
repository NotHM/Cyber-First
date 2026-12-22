# Unit 04 Summative 50-Question Mastery Exam (Zero Spoilers)

50 comprehensive items (`10 L1`, `10 L2`, `10 L3`, `10 L4`, `10 L5`). Teacher key is stored separately in [unit-test-50-answer-key.md](./unit-test-50-answer-key.md).

---

**1.** `[L1 · Shell-Bash]` Which line must appear first in a portable Bash script?

- **A.** #!/usr/bin/env bash
- **B.** // bash
- **C.** #set -e
- **D.** import bash

**2.** `[L1 · Shell-Bash]` Which exit status means a Bash command succeeded?

- **A.** 127
- **B.** 2
- **C.** 0
- **D.** 1

**3.** `[L1 · Shell-Bash]` Which special variable holds the exit code of the last foreground command?

- **A.** $@
- **B.** $!
- **C.** $$
- **D.** $?

**4.** `[L1 · Shell-Bash]` Which special variable holds the script's own process ID (PID)?

- **A.** $$
- **B.** $0
- **C.** $#
- **D.** $?

**5.** `[L1 · Shell-Bash]` Which keyword stops the current loop iteration and jumps to the next one?

- **A.** continue
- **B.** return
- **C.** exit
- **D.** break

**6.** `[L1 · Shell-Bash]` Which conditional construct branches cleanly across multiple string patterns?

- **A.** for
- **B.** until
- **C.** case
- **D.** while

**7.** `[L1 · Shell-Bash]` Which command prints the contents of a variable safely with format placeholders?

- **A.** cut
- **B.** touch
- **C.** printf
- **D.** chmod

**8.** `[L1 · Shell-Bash]` What does the regex anchor `^` match?

- **A.** End of line
- **B.** Start of line
- **C.** Any digit
- **D.** Literal caret only

**9.** `[L1 · CompTIA-ITF+]` What does CIA stand for in information security?

- **A.** Cloud, Internet, Auth
- **B.** Code, Input, Access
- **C.** Control, Identity, Audit
- **D.** Confidentiality, Integrity, Availability

**10.** `[L1 · CompTIA-Sec+]` Which authentication factor is a hardware FIDO2 security key?

- **A.** Somewhere you are
- **B.** Something you have
- **C.** Something you are
- **D.** Something you know

**11.** `[L2 · Shell-Bash]` Contrast `break` and `exit 1` inside a Bash `for` loop.

- **A.** break exits only the loop; exit 1 terminates the entire script
- **B.** Both do identical things
- **C.** break deletes variables
- **D.** exit 1 skips one iteration

**12.** `[L2 · Shell-Bash]` Explain why `set -x` is valuable when debugging a failing Bash script.

- **A.** Disables variables
- **B.** Formats code neatly
- **C.** Fixes syntax errors automatically
- **D.** Prints each expanded command and argument right before execution

**13.** `[L2 · Shell-Bash]` Contrast `while` and `until` loops in Bash.

- **A.** while loops on exit 0 (true); until loops while non-zero (false)
- **B.** Identical
- **C.** until runs forever
- **D.** while reads only integers

**14.** `[L2 · Shell-Bash]` Why should every command substitution use `$(...)` instead of backticks?

- **A.** Backticks need root
- **B.** `$(...)` nests cleanly and avoids subtle backslash escaping bugs
- **C.** Backticks fail in Linux
- **D.** `$(...)` encrypts output

**15.** `[L2 · Shell-Bash]` Explain why double quotes `"$file"` are mandatory around filenames in Bash.

- **A.** Converts to uppercase
- **B.** Disables variables
- **C.** Prevents word splitting on spaces and unintended wildcard globbing
- **D.** Creates symlinks

**16.** `[L2 · Shell-Bash]` Contrast `return` inside a function with `exit` inside a script.

- **A.** return sets function status; exit terminates the whole shell process
- **B.** return terminates terminal
- **C.** Identical
- **D.** exit returns strings

**17.** `[L2 · CompTIA-Sec+]` How does `re.fullmatch` differ from `re.search` in Python security validators?

- **A.** fullmatch ignores case
- **B.** search is stricter
- **C.** fullmatch checks entire string; search matches partial substrings
- **D.** Identical

**18.** `[L2 · CompTIA-Sec+]` Why must salted passwords never be tested solely against length without checking common patterns?

- **A.** Dictionaries only hold numbers
- **B.** Salts expire weekly
- **C.** Attackers try top-10,000 leaked passwords like `Password123!` first
- **D.** Long passwords run slowly

**19.** `[L2 · CompTIA-ITF+]` Explain the difference between Authentication and Authorization.

- **A.** AuthN proves identity; AuthZ verifies permitted actions for that identity
- **B.** AuthZ hashes passwords
- **C.** Identical
- **D.** AuthN grants admin rights

**20.** `[L2 · Shell-Bash]` Why does `set -euo pipefail` prevent silent data corruption in backup pipelines?

- **A.** Compresses twice
- **B.** Aborts immediately if `tar` fails before empty backups return 0
- **C.** Skips permissions
- **D.** Deletes old backups

**21.** `[L3 · Shell-Bash]` Given `log='CVE-2025-1001 from 203.0.113.5'`, what does `extract_iocs_regex` extract?

- **A.** cve_ids=['CVE-2025-1001'], ipv4_addrs=['203.0.113.5']
- **B.** Raises ValueError
- **C.** Only port 22
- **D.** Empty dict

**22.** `[L3 · Shell-Bash]` What does `"${#my_str}"` evaluate to in Bash for `my_str="cyber"`?

- **A.** 4
- **B.** 0
- **C.** cyber
- **D.** 5

**23.** `[L3 · Shell-Bash]` In Bash string manipulation, what does `${name^^}` produce for `name="alice"` (Bash 4+)?

- **A.** ecila
- **B.** 5
- **C.** alice
- **D.** ALICE

**24.** `[L3 · Shell-Bash]` Given `arr=(web db fw)`, what does `"${#arr[@]}"` return?

- **A.** web
- **B.** 3
- **C.** 6
- **D.** 0

**25.** `[L3 · Shell-Bash]` Which arithmetic check tests whether `$tries` is greater than 3 inside `[[`?

- **A.** [[ -f $tries ]]
- **B.** [[ $tries = 3 ]]
- **C.** [[ "$tries" > 3 ]]
- **D.** [[ "$tries" -gt 3 ]]

**26.** `[L3 · Shell-Bash]` What does `lint_bash_script` output on strict `set -euo pipefail` + quoted vars?

- **A.** ['MISSING_SHEBANG']
- **B.** ['LEGACY_BACKTICKS']
- **C.** [] (empty findings list)
- **D.** SyntaxError

**27.** `[L3 · Shell-Bash]` Which operator appends a default value if `$PORT` is unset without mutating `$PORT`?

- **A.** ${PORT:?8443}
- **B.** ${#PORT}
- **C.** ${PORT%8443}
- **D.** ${PORT:-8443}

**28.** `[L3 · Shell-Bash]` Which command runs `backup.sh` under syntax validation?

- **A.** cat backup.sh
- **B.** bash -x backup.sh
- **C.** bash -n backup.sh
- **D.** chmod 000 backup.sh

**29.** `[L3 · CompTIA-ITF+]` Classify `ransomware_lockout` in `classify_cia_impact`.

- **A.** Authorization
- **B.** Confidentiality
- **C.** Availability
- **D.** Integrity

**30.** `[L3 · Shell-Bash]` Write a Bash conditional testing if directory `"$1"` exists.

- **A.** [[ -z "$1" ]]
- **B.** [[ -d "$1" ]]
- **C.** [[ -f "$1" ]]
- **D.** [[ -n "$1" ]]

**31.** `[L4 · Shell-Bash]` A script runs `cd "$TARGET" && rm -rf *` WITHOUT `set -e`. When `$TARGET` doesn't exist, what deletes?

- **A.** Nothing happens
- **B.** Deletes /tmp only
- **C.** Current working directory files!
- **D.** Throws Python error

**32.** `[L4 · Shell-Bash]` A script runs `cd "$TARGET"; rm -rf *` without `set -e`. `$TARGET` fails to exist. What breaks?

- **A.** Nothing deletes
- **B.** Bash auto-stops
- **C.** Only hidden files delete
- **D.** rm -rf * wipes the caller's current directory!

**33.** `[L4 · Shell-Bash]` Why does `for f in $(cat files.txt)` break on `incident report.txt`?

- **A.** cat removes .txt
- **B.** Command substitution splits on spaces into `incident` and `report.txt`
- **C.** for requires integers
- **D.** files.txt is read-only

**34.** `[L4 · CompTIA-Sec+]` A regex `\d+\.\d+\.\d+\.\d+` matches `999.999.999.999`. What must validation verify next?

- **A.** String contains spaces
- **B.** File is executable
- **C.** Each octet integer falls within 0..255
- **D.** Port is 22

**35.** `[L4 · Roadmap-Cyber]` Why does `extract_failed_ips` run `grep 'Failed password'` BEFORE `grep -Eo` IPv4 extraction?

- **A.** Sorts faster only
- **B.** Makes IPv4 regex invalid
- **C.** Avoids counting IPs from successful `Accepted publickey` lines
- **D.** Disables stderr

**36.** `[L4 · Shell-Bash]` A teammate sets `set -e` then writes `count=$(grep -c ERR app.log)`. When zero errors occur, script crashes! Why?

- **A.** grep exits 1 on 0 matches, triggering set -e
- **B.** count cannot be 0
- **C.** app.log is deleted
- **D.** grep lacks -c

**37.** `[L4 · CompTIA-Sec+]` Why does `validate_password` check lowercase, uppercase, digit, symbol AND common pattern denylist?

- **A.** Allows 4-char passwords
- **B.** Replaces MFA
- **C.** Blocks weak predictable `Admin123!` passes matching old rule checks
- **D.** Slows CPU hashing

**38.** `[L4 · Shell-Bash]` Analyze `cp -R "$src"/. "$dst"/` vs `cp -R $src $dst` when `$src` is `"my logs"`.

- **A.** Copies only .txt
- **B.** Unquoted is faster
- **C.** Both fail on macOS
- **D.** Quoted `/.` handles spaces/dotfiles safely; unquoted breaks paths

**39.** `[L4 · Shell-Bash]` Why does `trap cleanup EXIT` outperform calling `cleanup` at the bottom line of a script?

- **A.** Runs twice faster
- **B.** Runs even if `set -e` aborts halfway through on line 12
- **C.** Compresses files
- **D.** Disables signals

**40.** `[L4 · Shell-Bash]` An automated scanner flags `NOW=`date`` in a production script. Why replace with `NOW="$(date)"`?

- **A.** `$(date)` caches output
- **B.** Required by NTFS
- **C.** Modern `$()` nests cleanly and passes strict linters safely
- **D.** Backticks return UTC only

**41.** `[L5 · Shell-Bash]` Architect a bulletproof Bash deployment script for handling sensitive audit archives.

- **A.** Store passwords inline
- **B.** Use #!/bin/sh with global /tmp/fixed.txt and chmod 777
- **C.** Skip quoting and ignore exit codes
- **D.** set -euo pipefail, mktemp -d + trap EXIT, quoted vars, shellcheck

**42.** `[L5 · Shell-Bash]` Defend using `while IFS= read -r line` over `for line in $(cat file)` for security log parsers.

- **A.** Disables regex
- **B.** Loads file into RAM twice
- **C.** Keeps spaces, blocks `*` globs, streams lines in constant memory
- **D.** Runs faster only for 2 lines

**43.** `[L5 · CompTIA-Sec+]` Select the best authentication policy for an admin portal replacing 8-char rotating passwords.

- **A.** Force 8-char password rotation every 14 days
- **B.** Remove passwords completely
- **C.** 14+ char passphrases + leaked-password blocklist + hardware FIDO2 MFA
- **D.** Use SMS only

**44.** `[L5 · CompTIA-Sec+]` A script parses user-supplied filenames into `eval "ls $INPUT"`. Critique and remediate.

- **A.** CRITICAL command injection via `eval`; pass quoted array args
- **B.** Use backticks
- **C.** Safe if INPUT has no spaces
- **D.** Add `set -x`

**45.** `[L5 · Roadmap-Cyber]` Compare writing a 50-line log parser in Bash vs Python.

- **A.** Python cannot call files
- **B.** Bash glues Unix streams; Python excels at JSON, logic & unittest
- **C.** Always use C++
- **D.** Bash cannot parse text

**46.** `[L5 · CompTIA-ITF+]` Evaluate how `set -euo pipefail` + `trap` aligns with Availability and Integrity.

- **A.** Replaces encryption
- **B.** Halts partial failures (Integrity) and frees stuck locks (Avail)
- **C.** Only helps Confidentiality
- **D.** Slows disk I/O

**47.** `[L5 · Shell-Bash]` Why automate Bash regression tests inside isolated `mktemp -d` sandboxes?

- **A.** Prevents host filesystem side effects and gives repeatable CI runs
- **B.** Deletes `/etc` safely
- **C.** Skips `bash -n`
- **D.** Requires root

**48.** `[L5 · Shell-Bash]` Recommend how to handle missing optional config flags cleanly in CLI scripts.

- **A.** Turn off `set -u`
- **B.** Ignore all arguments
- **C.** Use `${1:-def}` for optional and `${1:?err}` for mandatory args
- **D.** Use hardcoded `/tmp`

**49.** `[L5 · CompTIA-ITF+]` A junior analyst claims 'CIA Triad only applies to network encryption.' Refute with one example each.

- **A.** Integrity means passwords
- **B.** Availability means open Wi-Fi
- **C.** CIA only covers firewalls
- **D.** Conf=ACLs/crypto, Integ=hashes/logs, Avail=RAID/DRP/failover

**50.** `[L5 · Shell-Bash]` Synthesize why `shellcheck` + `unittest` + paper-first trace tables produce safer security automation.

- **A.** Linters catch syntax, tests check edges, paper traces clarify rules
- **B.** Only helps Python
- **C.** Eliminates all CVEs forever
- **D.** Reduces code comments
