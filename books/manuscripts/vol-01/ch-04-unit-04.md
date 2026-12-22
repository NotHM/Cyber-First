# Chapter 4: Bash Scripting, Regular Expressions, Debugging & Security Hygiene

> **Course:** ITS/CIS 101 · Year 1 Semester 1 · **Pacing:** 60 Hours (24 Classroom / 36 Lab)  
> **Standards:** shell-bash.pdf (Bash Scripting, Regex, Debugging, Error Handling) · RH134 U1 · ITF+ U4–U5

## Opening Case & Architecture

An unquoted `rm -rf $BUILD_DIR/*` runs with an empty variable and targets `/`, while a naive log script grabs `192.168.1.999` or drops spaces in filenames. Today you bulletproof Bash scripts with `set -euo pipefail`, `trap`, arrays, functions, Extended Regex, and foundational CIA/password hygiene.

:::meme
**This Is Fine Dog — Unquoted Bash Edition**  
- *Broken Approach:* Writing `#!/bin/bash` with no `set -euo pipefail`, legacy backticks, and `rm -rf $DIR/`.  
- *Engineering Standard:* Adding `#!/usr/bin/env bash`, `set -euo pipefail`, `trap cleanup EXIT`, quoted `"${DIR:?}"`, and `bash -n` checks.
:::

## Lessons Overview

- **4.1 — Script Anatomy, Editors (`vim`/`nano`), Variables, Arrays & Safe I/O:** Write portable `#!/usr/bin/env bash` scripts, use indexed/associative arrays, `local` scope, `printf`, heredocs, and exit codes (`$?`).
- **4.2 — Conditionals (`if`/`case`), Loops, Arguments (`$1..$#`, `$@`, `shift`) & Functions:** Handle positional args cleanly with `"$@"` and `shift`, write reusable functions, and check string/numeric/file-test operators.
- **4.3 — BRE/ERE Regular Expressions, `set -euo pipefail`, `trap`, `set -x` & Security Hygiene:** Author ERE patterns for IPv4/CVEs, harden scripts with `trap`/`bash -n`/`shellcheck`, and apply CIA Triad + password/MFA rules.

:::hand-and-proof
### Paper-First Computation & Trace Exercise
1. What special Bash variable holds the exit code of the immediately preceding command? (`____`)
2. Write the exact 3-flag strict safety directive that stops scripts on command errors, unset variables, and pipe failures: `____________________`.
3. Write an Extended Regular Expression (ERE) matching a CVE identifier like `CVE-2024-3094` (`____________________`).
4. **Trace/Refactor:** Refactor this dangerous snippet into strict, quoted Bash: `for f in $(ls $DIR); do rm $DIR/$f; done` -> write safe glob loop handling filenames with spaces.
5. **Proof/Rationale:** Write a 2-column analysis mapping three real incidents (`stolen database backup`, `altered SHA-256 checksum`, `flooded web server`) to the **CIA Triad** and justifying why password length >= 12 + MFA beats complexity rules alone.
:::

:::bug-hunt
### Tiered Debugging Challenges
1. **Tier 1 — Legacy Backticks & Word-Splitting on Spaces:** `FILES=`ls $SRC`; cp $FILES $DST` — Use `"$SRC"` and `"$DST"` double quotes, prefer arrays or glob loops `for f in "$SRC"/*; do`, and replace backticks with `$(...)`.
2. **Tier 2 — Unset Variable Catastrophe (`rm -rf $TMP/`):** `rm -rf $WORKDIR/cache` — Without `set -u` or `${WORKDIR:?}`, an unset `$WORKDIR` expands to `rm -rf /cache`! Always enforce `set -euo pipefail` + `${VAR:?}`.
3. **Tier 3 — Weak Password Policy Allowing `Password123!`:** `valid = len(pw) >= 8 and has_upper and has_digit` — Short complexity checklists approve dictionary words like `Password123!`; enforce >= 12 chars, ban common lists, and pair with MFA.
:::

## Canonical Terminology Reference

| Term | Operational Meaning | Cert / Standard |
|---|---|---|
| ``#!/usr/bin/env bash` Advantage` | Looks up `bash` on `$PATH` portably across Linux (`/bin/bash`) and macOS/BSD (`/usr/local/bin/bash`). | `Shell-Bash` |
| ``set -e` (errexit)` | Aborts script immediately if an unguarded command returns a non-zero exit status. | `Shell-Bash` |
| ``set -u` (nounset)` | Treats expanding an unset variable as an error instead of silently substituting empty string. | `Shell-Bash` |
| ``set -o pipefail`` | Makes a pipeline fail if ANY stage fails, not just the rightmost command. | `Shell-Bash` |
| ``"$@"` vs `"$*"`` | `"$@"` expands each positional argument separately preserving spaces; `"$*"` joins into one string. | `Shell-Bash` |
| ``$#`, `$0`, `$?`, `$$`` | `$#` arg count, `$0` script name, `$?` last exit code, `$$` current shell PID. | `Shell-Bash` |
| ``trap 'rm -rf "$TMP"' EXIT`` | Registers guaranteed cleanup code running when a script exits normally or via error/signal. | `Shell-Bash` |
| ``bash -n script.sh` vs `bash -x`` | `-n` validates syntax without running commands; `-x` prints trace of expanded commands live. | `Shell-Bash` |
| ``shellcheck` Static Analyzer` | Catches unquoted variables, SC2086 word splitting, dead code, and bashisms before runtime. | `Shell-Bash` |
| ``[[ ... ]]` vs `[ ... ]`` | `[[` is a Bash keyword preventing word splitting/globbing on vars and supporting `=~` regex. | `Shell-Bash` |
| `File Tests `-f`, `-d`, `-e`, `-r`, `-x`` | `-f` regular file, `-d` directory, `-e` exists, `-r` readable, `-x` executable. | `Shell-Bash` |
| `Numeric vs String Comparison in `[[`` | `-eq/-ne/-lt/-gt` compare integers; `==/!=/</>` compare strings lexicographically. | `Shell-Bash` |
| ``local` Keyword Inside Functions` | Scopes variables strictly to the function rather than mutating global state accidentally. | `Shell-Bash` |
| `Indexed vs Associative Array` | `arr=(a b)` uses integer indices; `declare -A map` (Bash 4+) uses string keys. | `Shell-Bash` |
| `Here Document `<<'EOF'` vs Here String `<<<`` | Quoted `<<'EOF'` prevents variable expansion inside multi-line blocks; `<<< "$var"` feeds one string on stdin. | `Shell-Bash` |
| `BRE vs ERE Regex (`grep` vs `grep -E`)` | ERE enables `+`, `?`, `|`, `()` without backslash escaping required in Basic Regex. | `Shell-Bash` |
| `Regex Anchors `^` and `$`` | `^` anchors match start of string/line; `$` anchors end—prevents partial bypasses. | `Shell-Bash` |
| ``source script.sh` vs `./script.sh`` | `source` runs in the CURRENT shell (modifying its vars/cwd); `./script.sh` runs in a subshell. | `Shell-Bash` |
| ``printf` vs `echo`` | `printf` handles format strings deterministically without echo's inconsistent flag/escape quirks. | `Shell-Bash` |
| `CIA Triad Pillars` | Confidentiality (privacy), Integrity (accuracy/untampered), Availability (uptime/access). | `CompTIA-Sec+` |
| `Authentication vs Authorization vs Accounting` | AuthN = who you are; AuthZ = what you can access; Accounting = logs of what you did. | `CompTIA-ITF+` |
| `Password Length vs Complexity` | Long passphrases (>=12-16 chars) resist brute-force better than short symbol substitutions. | `CompTIA-Sec+` |
| `MFA Factor Categories` | Something you know (PIN), something you have (FIDO2 key), something you are (biometric). | `CompTIA-Sec+` |
| ``${VAR:?missing}` Parameter Expansion` | Immediately aborts with error message if VAR is unset or empty—prevents dangerous `rm -rf /`. | `Shell-Bash` |

## Student Lab & Verification Checkpoint

Review full worked notes in [Unit 04 Chapter](../../../04-Bash-Scripting-Regex-and-Security-Hygiene/readme.md), verify all code safely offline in [Student Walkthrough](../../../0-student_files/unit-04/STUDENT_WALKTHROUGH.md), and uphold the [Lab Safety & Ethics Charter](../../../0-documentation/lab-safety-and-ethics-charter.md).

:::metacognition
- Which invariant in Unit 04 can fail silently even when syntax checks look clean?
- How do your Python unit assertions and Bash `set -euo pipefail` guards prove correctness without manual guesswork?
:::

:::teacher
### Teacher's Edition Notes, Facilitation & Diagnostic Key
- **Pacing Note:** Spend minimum 30 minutes on paper worksheet drills (`What special Bash variable holds the exit code of the immediately preceding command? (`____`)`) before opening terminals.
- **Socratic Prompt:** Ask students why `Tier 1 — Legacy Backticks & Word-Splitting on Spaces` passes naive visual inspection yet fails automated verification.
- **Sample Mastery Exam Answers (Q1–Q5 Preview):**
- **Q1:** `A` (L1, `Shell-Bash`) — The shebang tells the kernel which interpreter executes the script.
- **Q2:** `C` (L1, `Shell-Bash`) — 0 denotes success across POSIX.
- **Q3:** `D` (L1, `Shell-Bash`) — $? captures the previous command's exit status.
- **Q4:** `A` (L1, `Shell-Bash`) — $$ returns the shell PID.
- **Q5:** `A` (L1, `Shell-Bash`) — continue skips remaining body statements for the current iteration.
- Full 50-question key: `04-Bash-Scripting-Regex-and-Security-Hygiene/quizzes/unit-test-50-answer-key.md`.
:::
