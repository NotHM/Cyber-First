# Unit 04 — Bash Scripting, Regular Expressions, Debugging & Security Hygiene

> **Course:** ITS/CIS 101 · Year 1 Semester 1 · **Volume 1: Computing Hardware, Operating Systems & Shell/Bash Foundations**  
> **Pacing:** 60 Hours (24 Classroom / 36 Lab)  
> **Certification & Roadmap Mapping:** shell-bash.pdf (Bash Scripting, Regex, Debugging, Error Handling) · RH134 U1 · ITF+ U4–U5

[Back to Curriculum Roadmap](../README.md) · [Unit Guide](./unit-guide.md) · [Setup Guide](./setup-guide.md) · [Paper Worksheet](./handwritten/handwritten-worksheet.md) · [Flashcards](./flashcards/unit-flashcards.md) · [Audiobook Script](./audiobook/unit-04-audiobook-script.md) · [50-Q Exam](./quizzes/unit-test-50.md) · [Student Starter Labs](../0-student_files/unit-04/STUDENT_WALKTHROUGH.md)

---

## 1. Opening Case Study: The Unquoted `$TARGET` Wipeout & The Midnight Regex False Positive

An unquoted `rm -rf $BUILD_DIR/*` runs with an empty variable and targets `/`, while a naive log script grabs `192.168.1.999` or drops spaces in filenames. Today you bulletproof Bash scripts with `set -euo pipefail`, `trap`, arrays, functions, Extended Regex, and foundational CIA/password hygiene.

Why does this matter? Because in production cybersecurity and enterprise IT, misconfigurations do not announce themselves politely. Every unit in **Cyber-First** teaches you the mental model FIRST, proves it on paper SECOND, automates verification in **Bash + Python 3** THIRD, and pressure-tests your judgment under Bloom's Level 4–5 incident scenarios!

```text
+-------------------------------------------------------------------------+
|               CYBER-FIRST UNIT 04 ENGINEERING WORKFLOW                 |
+-------------------------------------------------------------------------+
|  1. Pre-Unit Baseline  -->  2. Paper Worksheet (Offline Proofs/Tracing) |
|         |                                     |                         |
|         v                                     v                         |
|  3. Lessons .1 to .3   -->  4. Lesson .4 Tiered Bug Hunt & Quiz 1/2    |
|         |                                     |                         |
|         v                                     v                         |
|  5. Red -> Green TDD Labs (Python & Bash) --> 6. Lesson .5 Studio Demo  |
+-------------------------------------------------------------------------+
```

---

## 2. Five-Lesson Study Map

| Lesson | Topic & Focus | Standards | Quick Links |
|---|---|---|---|
| `4.1` | [Script Anatomy, Editors (`vim`/`nano`), Variables, Arrays & Safe I/O](./01-Bash-Script-Anatomy-Variables-Arrays-and-IO/readme.md) | Shell-Bash · RH134 U1 | [Plan](./01-Bash-Script-Anatomy-Variables-Arrays-and-IO/lesson-plan.md) · [Worksheet](./01-Bash-Script-Anatomy-Variables-Arrays-and-IO/student-lesson.md) · [Slides](./01-Bash-Script-Anatomy-Variables-Arrays-and-IO/slides/slides.md) |
| `4.2` | [Conditionals (`if`/`case`), Loops, Arguments (`$1..$#`, `$@`, `shift`) & Functions](./02-Conditionals-Loops-Arguments-and-Functions/readme.md) | Shell-Bash · RH134 U1 | [Plan](./02-Conditionals-Loops-Arguments-and-Functions/lesson-plan.md) · [Worksheet](./02-Conditionals-Loops-Arguments-and-Functions/student-lesson.md) · [Slides](./02-Conditionals-Loops-Arguments-and-Functions/slides/slides.md) |
| `4.3` | [BRE/ERE Regular Expressions, `set -euo pipefail`, `trap`, `set -x` & Security Hygiene](./03-Regex-Strict-Error-Handling-and-Debugging/readme.md) | Shell-Bash · ITF+ U4–U5 | [Plan](./03-Regex-Strict-Error-Handling-and-Debugging/lesson-plan.md) · [Worksheet](./03-Regex-Strict-Error-Handling-and-Debugging/student-lesson.md) · [Slides](./03-Regex-Strict-Error-Handling-and-Debugging/slides/slides.md) |
| `4.4` | [Unit 04 Review, Vocabulary Terms, Bug Hunt & Standards Check](./04-Review-Terms-Bug-Hunt-and-Standards-Check/readme.md) | Shell-Bash & ITF+ | [Plan](./04-Review-Terms-Bug-Hunt-and-Standards-Check/lesson-plan.md) · [Worksheet](./04-Review-Terms-Bug-Hunt-and-Standards-Check/student-lesson.md) · [Slides](./04-Review-Terms-Bug-Hunt-and-Standards-Check/slides/slides.md) |
| `4.5` | [Applied Cases (case1–case4) & Bash Linter + Log Triage Demo Day](./05-Studio-Projects-Cases-and-Demo-Day/readme.md) | Shell-Bash Capstone | [Plan](./05-Studio-Projects-Cases-and-Demo-Day/lesson-plan.md) · [Worksheet](./05-Studio-Projects-Cases-and-Demo-Day/student-lesson.md) · [Slides](./05-Studio-Projects-Cases-and-Demo-Day/slides/slides.md) |

---

## 3. Core Engineering Lessons (`.1`–`.3`) Deep Dive

### Lesson 4.1 — Script Anatomy, Editors (`vim`/`nano`), Variables, Arrays & Safe I/O

**Standards:** `Shell-Bash · RH134 U1`  
**Summary:** Write portable `#!/usr/bin/env bash` scripts, use indexed/associative arrays, `local` scope, `printf`, heredocs, and exit codes (`$?`).

When engineers skip foundational mental models in `Script Anatomy, Editors (`vim`/`nano`), Variables, Arrays & Safe I/O`, outages and breaches trace directly back to unverified assumptions. Always begin by classifying boundaries cleanly: identify inputs, trust zones, privilege requirements, and deterministic failure modes before running production changes.

#### Worked Mental-Model Check (4.1)
1. State the exact invariant or specification governing `Script Anatomy, Editors (`vim`/`nano`), Variables, Arrays & Safe I/O`.
2. Verify edge inputs by hand before writing scripts or commands.
3. Log outputs with explicit verification criteria so configuration drift is caught automatically.

### Lesson 4.2 — Conditionals (`if`/`case`), Loops, Arguments (`$1..$#`, `$@`, `shift`) & Functions

**Standards:** `Shell-Bash · RH134 U1`  
**Summary:** Handle positional args cleanly with `"$@"` and `shift`, write reusable functions, and check string/numeric/file-test operators.

Building resilient systems means designing defensively at the boundary. In Lesson `4.2`, you analyze how real implementations isolate faults, enforce least privilege, and validate inputs deterministically across filesystems, network packets, or access policies.

#### Line-by-Line Demo Inspection (`4.2`)

```python
import re
print("[Unit 04 Worked Demo] Strict Bash & ERE Matcher")
pat = re.compile(r"^192\.168\.(\d{1,3})\.(\d{1,3})$")
for sample in ("192.168.10.25", "192.168.10.25.9"):
    print(sample, "-> strict fullmatch:", bool(pat.fullmatch(sample)))
```

And the companion strict Bash safeguard pattern:

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 04 Bash Demo] Strict Unofficial Mode + Regex"
line="192.168.10.25"
[[ "$line" =~ ^[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+$ ]] && echo "Valid IPv4 pattern: $line"
```

### Lesson 4.3 — BRE/ERE Regular Expressions, `set -euo pipefail`, `trap`, `set -x` & Security Hygiene

**Standards:** `Shell-Bash · ITF+ U4–U5`  
**Summary:** Author ERE patterns for IPv4/CVEs, harden scripts with `trap`/`bash -n`/`shellcheck`, and apply CIA Triad + password/MFA rules.

Every security control must be **observable and testable**. A rule or configuration that exists only in documentation fails under real load; automating checks cleanly in Python `unittest` and POSIX `bash` scripts guarantees repeatable baseline verification across laptops, VMs, and CI/CD pipelines.

### Security Architecture & Verification Matrix (`Confidentiality · Integrity · Availability`)

| Pillar | What Unit 04 Protects | How We Verify Automatically |
|---|---|---|
| **Confidentiality** | Least-privilege boundaries, restricted data access, encrypted transport/storage | Policy assertion tests + negative unauthorized-access test cases |
| **Integrity** | Deterministic syntax, checksum/hash checks, strict error-handling flags | `set -euo pipefail`, `bash -n`, immutable digest/order assertions |
| **Availability** | Fail-closed input validation, redundancy failover, clean cleanup on exit | Edge boundary inputs + `trap` sandbox isolation + recovery SLAs |

### Step-by-Step Line-by-Line Code & Lab Strategy

1. **Inspect inputs and types first:** Never trust unvalidated filenames, IPs, ports, or config lines; reject missing keys or out-of-range fields cleanly with `ValueError` or non-zero Bash status.
2. **Enforce fail-closed defaults:** When an access check, trunk audit, firewall ACL, or RoE authorization gate lacks an explicit match, deny/fail safely instead of falling open.
3. **Quote and canonicalize:** In Bash scripts, double-quote `"$var"`, capture command outputs cleanly before comparing, and isolate tests inside `mktemp -d` with cleanup `trap` handlers.
4. **Verify Red -> Green:** Confirm `0-student_files/unit-04/test_lab.py` and `test_bash_lab.sh` FAIL before coding, then engineer minimal pure-stdlib fixes until 100% GREEN.

---

## 4. Lesson 04.4 Review: Canonical Vocabulary & Concepts Glossary

Study every core term below using active recall, printed flashcards, or `python3 tools/flashcard_drill.py --unit 04`:

| Term / Concept | Technical Definition & Operational Significance | Bloom's | Cert Tag | Topic |
|---|---|---|---|---|
| ``#!/usr/bin/env bash` Advantage` | Looks up `bash` on `$PATH` portably across Linux (`/bin/bash`) and macOS/BSD (`/usr/local/bin/bash`). | L2 Understand | `Shell-Bash` | Anatomy |
| ``set -e` (errexit)` | Aborts script immediately if an unguarded command returns a non-zero exit status. | L1 Remember | `Shell-Bash` | Error Handling |
| ``set -u` (nounset)` | Treats expanding an unset variable as an error instead of silently substituting empty string. | L1 Remember | `Shell-Bash` | Error Handling |
| ``set -o pipefail`` | Makes a pipeline fail if ANY stage fails, not just the rightmost command. | L2 Understand | `Shell-Bash` | Error Handling |
| ``"$@"` vs `"$*"`` | `"$@"` expands each positional argument separately preserving spaces; `"$*"` joins into one string. | L2 Understand | `Shell-Bash` | Arguments |
| ``$#`, `$0`, `$?`, `$$`` | `$#` arg count, `$0` script name, `$?` last exit code, `$$` current shell PID. | L1 Remember | `Shell-Bash` | Special Vars |
| ``trap 'rm -rf "$TMP"' EXIT`` | Registers guaranteed cleanup code running when a script exits normally or via error/signal. | L3 Apply | `Shell-Bash` | Error Handling |
| ``bash -n script.sh` vs `bash -x`` | `-n` validates syntax without running commands; `-x` prints trace of expanded commands live. | L2 Understand | `Shell-Bash` | Debugging |
| ``shellcheck` Static Analyzer` | Catches unquoted variables, SC2086 word splitting, dead code, and bashisms before runtime. | L1 Remember | `Shell-Bash` | Debugging |
| ``[[ ... ]]` vs `[ ... ]`` | `[[` is a Bash keyword preventing word splitting/globbing on vars and supporting `=~` regex. | L2 Understand | `Shell-Bash` | Conditionals |
| `File Tests `-f`, `-d`, `-e`, `-r`, `-x`` | `-f` regular file, `-d` directory, `-e` exists, `-r` readable, `-x` executable. | L1 Remember | `Shell-Bash` | Operators |
| `Numeric vs String Comparison in `[[`` | `-eq/-ne/-lt/-gt` compare integers; `==/!=/</>` compare strings lexicographically. | L2 Understand | `Shell-Bash` | Operators |
| ``local` Keyword Inside Functions` | Scopes variables strictly to the function rather than mutating global state accidentally. | L2 Understand | `Shell-Bash` | Functions |
| `Indexed vs Associative Array` | `arr=(a b)` uses integer indices; `declare -A map` (Bash 4+) uses string keys. | L2 Understand | `Shell-Bash` | Data Types |
| `Here Document `<<'EOF'` vs Here String `<<<`` | Quoted `<<'EOF'` prevents variable expansion inside multi-line blocks; `<<< "$var"` feeds one string on stdin. | L2 Understand | `Shell-Bash` | Input/Output |
| `BRE vs ERE Regex (`grep` vs `grep -E`)` | ERE enables `+`, `?`, `|`, `()` without backslash escaping required in Basic Regex. | L2 Understand | `Shell-Bash` | Regex |
| `Regex Anchors `^` and `$`` | `^` anchors match start of string/line; `$` anchors end—prevents partial bypasses. | L2 Understand | `Shell-Bash` | Regex |
| ``source script.sh` vs `./script.sh`` | `source` runs in the CURRENT shell (modifying its vars/cwd); `./script.sh` runs in a subshell. | L2 Understand | `Shell-Bash` | Execution |
| ``printf` vs `echo`` | `printf` handles format strings deterministically without echo's inconsistent flag/escape quirks. | L2 Understand | `Shell-Bash` | Input/Output |
| `CIA Triad Pillars` | Confidentiality (privacy), Integrity (accuracy/untampered), Availability (uptime/access). | L1 Remember | `CompTIA-Sec+` | Security Core |
| `Authentication vs Authorization vs Accounting` | AuthN = who you are; AuthZ = what you can access; Accounting = logs of what you did. | L2 Understand | `CompTIA-ITF+` | Access Control |
| `Password Length vs Complexity` | Long passphrases (>=12-16 chars) resist brute-force better than short symbol substitutions. | L2 Understand | `CompTIA-Sec+` | Passwords |
| `MFA Factor Categories` | Something you know (PIN), something you have (FIDO2 key), something you are (biometric). | L1 Remember | `CompTIA-Sec+` | Authentication |
| ``${VAR:?missing}` Parameter Expansion` | Immediately aborts with error message if VAR is unset or empty—prevents dangerous `rm -rf /`. | L3 Apply | `Shell-Bash` | Safety |

---

## 5. Tiered Bug Hunt: What Fails in Real Operations

> **This Is Fine Dog — Unquoted Bash Edition**  
> - *Naive / Broken Habit:* Writing `#!/bin/bash` with no `set -euo pipefail`, legacy backticks, and `rm -rf $DIR/`.  
> - *Cyber-First Engineering Standard:* Adding `#!/usr/bin/env bash`, `set -euo pipefail`, `trap cleanup EXIT`, quoted `"${DIR:?}"`, and `bash -n` checks.

### Tier 1 — Legacy Backticks & Word-Splitting on Spaces

```text
FILES=`ls $SRC`; cp $FILES $DST
```

> **Root Cause & Fix:** Use `"$SRC"` and `"$DST"` double quotes, prefer arrays or glob loops `for f in "$SRC"/*; do`, and replace backticks with `$(...)`.

### Tier 2 — Unset Variable Catastrophe (`rm -rf $TMP/`)

```text
rm -rf $WORKDIR/cache
```

> **Root Cause & Fix:** Without `set -u` or `${WORKDIR:?}`, an unset `$WORKDIR` expands to `rm -rf /cache`! Always enforce `set -euo pipefail` + `${VAR:?}`.

### Tier 3 — Weak Password Policy Allowing `Password123!`

```text
valid = len(pw) >= 8 and has_upper and has_digit
```

> **Root Cause & Fix:** Short complexity checklists approve dictionary words like `Password123!`; enforce >= 12 chars, ban common lists, and pair with MFA.

---

## 6. Paper-First Computation & Verification Bridge

Before touching your keyboard for automated grading, complete [handwritten-worksheet.md](./handwritten/handwritten-worksheet.md) cleanly on paper, then prove your paper work in Python via [handwritten_check.py](../0-student_files/unit-04/handwritten_check.py) and `python3 tools/check_handwritten.py --unit 04`.

- **Question 1 Drill:** What special Bash variable holds the exit code of the immediately preceding command? (`____`)
- **Question 2 Drill:** Write the exact 3-flag strict safety directive that stops scripts on command errors, unset variables, and pipe failures: `____________________`.
- **Question 3 Drill:** Write an Extended Regular Expression (ERE) matching a CVE identifier like `CVE-2024-3094` (`____________________`).

---

## 7. Hands-On TDD Lab, Bash Automation & Applied Cases (`.5`)

Run the Red -> Green workflow inside our offline-safe workspace (`0-student_files/unit-04/`):

```bash
python3 04-Bash-Scripting-Regex-and-Security-Hygiene/03-Regex-Strict-Error-Handling-and-Debugging/code/lesson_demo.py
bash 04-Bash-Scripting-Regex-and-Security-Hygiene/03-Regex-Strict-Error-Handling-and-Debugging/code/lesson_demo.sh
python3 -m unittest 0-student_files/unit-04/test_lab.py -v && bash 0-student_files/unit-04/test_bash_lab.sh
```

### Applied Studio Cases (`case1`–`case4` for Lesson `.5`)

- **`case1` — Static Bash Script Safety Linter:** Scan shell scripts for missing strict mode, legacy backticks, and unquoted destructive variables.
- **`case2` — Regex Auth-Log & CVE IOC Extractor:** Extract unique IPv4 attackers, usernames, and CVE IDs cleanly from syslog dumps.
- **`case3` — Strict Safe-Backup Automation CLI:** Implement quoted `trap`-protected directory archiving handling spaces in filenames.
- **`case4` — CIA Triad & Password/MFA Gatekeeper:** Enforce length >= 12, dictionary denylist, and CIA incident impact classification.

---

## 8. Safety, Ethics & Assessment Checkpoints

All labs follow [Lab Safety & Ethics Charter](../0-documentation/lab-safety-and-ethics-charter.md) inside isolated offline sandboxes with zero external network probes. Confirm mastery via [Quiz 1](./quizzes/quiz-1-concepts.md), [Quiz 2](./quizzes/quiz-2-application.md), the [50-Question Summative Exam](./quizzes/unit-test-50.md), and the [Book Chapter](../books/manuscripts/vol-01/ch-04-unit-04.md).
