# Unit 03 — Shell & Bash Fundamentals: CLI Navigation, Permissions & Pipes

> **Course:** ITS/CIS 101 · Year 1 Semester 1 · **Volume 1: Computing Hardware, Operating Systems & Shell/Bash Foundations**  
> **Pacing:** 55 Hours (22 Classroom / 33 Lab)  
> **Certification & Roadmap Mapping:** shell-bash.pdf (Intro, Shell Fundamentals, Permissions, Redirects/Pipes, Working with Text, Wildcards) · RH124 U1–5, U7

[Back to Curriculum Roadmap](../README.md) · [Unit Guide](./unit-guide.md) · [Setup Guide](./setup-guide.md) · [Paper Worksheet](./handwritten/handwritten-worksheet.md) · [Flashcards](./flashcards/unit-flashcards.md) · [Audiobook Script](./audiobook/unit-03-audiobook-script.md) · [50-Q Exam](./quizzes/unit-test-50.md) · [Student Starter Labs](../0-student_files/unit-03/STUDENT_WALKTHROUGH.md)

---

## 1. Opening Case Study: The `0040` Owner Lockout & The 2 AM Auth Log Pipeline

An administrator sets mode `0040` on a report owned by `alice:devs`, assuming Alice can still read it through her group—and locks Alice out while letting Bob read it! Ten minutes later, `auth.log` balloons to 40,000 lines during a brute-force attack. Tonight you master POSIX permissions, streams, and one-line Unix pipelines.

Why does this matter? Because in production cybersecurity and enterprise IT, misconfigurations do not announce themselves politely. Every unit in **Cyber-First** teaches you the mental model FIRST, proves it on paper SECOND, automates verification in **Bash + Python 3** THIRD, and pressure-tests your judgment under Bloom's Level 4–5 incident scenarios!

```text
+-------------------------------------------------------------------------+
|               CYBER-FIRST UNIT 03 ENGINEERING WORKFLOW                 |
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
| `3.1` | [Popular Shells, FHS Hierarchy, Navigation, Aliases & Help (`man`/`info`)](./01-CLI-Navigation-Popular-Shells-and-Help-Systems/readme.md) | Shell-Bash · RH124 U1–4 | [Plan](./01-CLI-Navigation-Popular-Shells-and-Help-Systems/lesson-plan.md) · [Worksheet](./01-CLI-Navigation-Popular-Shells-and-Help-Systems/student-lesson.md) · [Slides](./01-CLI-Navigation-Popular-Shells-and-Help-Systems/slides/slides.md) |
| `3.2` | [POSIX `rwx` Permissions, `setuid`/`setgid`/`sticky`, `umask`, Links & Wildcards](./02-POSIX-Permissions-Ownership-Links-and-Wildcards/readme.md) | Shell-Bash · RH124 U3, U7 | [Plan](./02-POSIX-Permissions-Ownership-Links-and-Wildcards/lesson-plan.md) · [Worksheet](./02-POSIX-Permissions-Ownership-Links-and-Wildcards/student-lesson.md) · [Slides](./02-POSIX-Permissions-Ownership-Links-and-Wildcards/slides/slides.md) |
| `3.3` | [Streams (`0/1/2`), Redirection, Pipes, Substitution & `grep`/`sed`/`awk`](./03-Streams-Pipes-Redirection-and-Text-Filters/readme.md) | Shell-Bash · RH124 U5 | [Plan](./03-Streams-Pipes-Redirection-and-Text-Filters/lesson-plan.md) · [Worksheet](./03-Streams-Pipes-Redirection-and-Text-Filters/student-lesson.md) · [Slides](./03-Streams-Pipes-Redirection-and-Text-Filters/slides/slides.md) |
| `3.4` | [Unit 03 Review, Vocabulary Terms, Bug Hunt & Standards Check](./04-Review-Terms-Bug-Hunt-and-Standards-Check/readme.md) | Shell-Bash & RH124 | [Plan](./04-Review-Terms-Bug-Hunt-and-Standards-Check/lesson-plan.md) · [Worksheet](./04-Review-Terms-Bug-Hunt-and-Standards-Check/student-lesson.md) · [Slides](./04-Review-Terms-Bug-Hunt-and-Standards-Check/slides/slides.md) |
| `3.5` | [Applied Cases (case1–case4) & POSIX Permission Auditor Demo Day](./05-Studio-Projects-Cases-and-Demo-Day/readme.md) | Shell-Bash Capstone | [Plan](./05-Studio-Projects-Cases-and-Demo-Day/lesson-plan.md) · [Worksheet](./05-Studio-Projects-Cases-and-Demo-Day/student-lesson.md) · [Slides](./05-Studio-Projects-Cases-and-Demo-Day/slides/slides.md) |

---

## 3. Core Engineering Lessons (`.1`–`.3`) Deep Dive

### Lesson 3.1 — Popular Shells, FHS Hierarchy, Navigation, Aliases & Help (`man`/`info`)

**Standards:** `Shell-Bash · RH124 U1–4`  
**Summary:** Compare bash/zsh/dash/fish/PowerShell, navigate absolute vs relative paths, use tab completion/history, and query `man` & `info`.

When engineers skip foundational mental models in `Popular Shells, FHS Hierarchy, Navigation, Aliases & Help (`man`/`info`)`, outages and breaches trace directly back to unverified assumptions. Always begin by classifying boundaries cleanly: identify inputs, trust zones, privilege requirements, and deterministic failure modes before running production changes.

#### Worked Mental-Model Check (3.1)
1. State the exact invariant or specification governing `Popular Shells, FHS Hierarchy, Navigation, Aliases & Help (`man`/`info`)`.
2. Verify edge inputs by hand before writing scripts or commands.
3. Log outputs with explicit verification criteria so configuration drift is caught automatically.

### Lesson 3.2 — POSIX `rwx` Permissions, `setuid`/`setgid`/`sticky`, `umask`, Links & Wildcards

**Standards:** `Shell-Bash · RH124 U3, U7`  
**Summary:** Convert symbolic/octal modes, trace owner-first precedence, manage hard vs symbolic links, and master `* ? [...] {...}` globs.

Building resilient systems means designing defensively at the boundary. In Lesson `3.2`, you analyze how real implementations isolate faults, enforce least privilege, and validate inputs deterministically across filesystems, network packets, or access policies.

#### Line-by-Line Demo Inspection (`3.2`)

```python
print("[Unit 03 Worked Demo] POSIX Mode Octal Decoder")
for mode in ("0750", "0640", "1777"):
    val = int(mode, 8)
    print(f"Mode {mode} -> owner={(val>>6)&7}, group={(val>>3)&7}, other={val&7}, special={val>>9}")
```

And the companion strict Bash safeguard pattern:

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 03 Bash Demo] Pipe & Log Counting"
printf "AUTH_FAIL\nAUTH_OK\nAUTH_FAIL\n" | grep -c "^AUTH_FAIL$"
```

### Lesson 3.3 — Streams (`0/1/2`), Redirection, Pipes, Substitution & `grep`/`sed`/`awk`

**Standards:** `Shell-Bash · RH124 U5`  
**Summary:** Combine `>`, `>>`, `2>`, `2>&1`, `|`, `$()`, `<()`, `grep`, `cut`, `tr`, `sed`, `awk`, `sort`, `uniq`, and `wc`.

Every security control must be **observable and testable**. A rule or configuration that exists only in documentation fails under real load; automating checks cleanly in Python `unittest` and POSIX `bash` scripts guarantees repeatable baseline verification across laptops, VMs, and CI/CD pipelines.

### Security Architecture & Verification Matrix (`Confidentiality · Integrity · Availability`)

| Pillar | What Unit 03 Protects | How We Verify Automatically |
|---|---|---|
| **Confidentiality** | Least-privilege boundaries, restricted data access, encrypted transport/storage | Policy assertion tests + negative unauthorized-access test cases |
| **Integrity** | Deterministic syntax, checksum/hash checks, strict error-handling flags | `set -euo pipefail`, `bash -n`, immutable digest/order assertions |
| **Availability** | Fail-closed input validation, redundancy failover, clean cleanup on exit | Edge boundary inputs + `trap` sandbox isolation + recovery SLAs |

### Step-by-Step Line-by-Line Code & Lab Strategy

1. **Inspect inputs and types first:** Never trust unvalidated filenames, IPs, ports, or config lines; reject missing keys or out-of-range fields cleanly with `ValueError` or non-zero Bash status.
2. **Enforce fail-closed defaults:** When an access check, trunk audit, firewall ACL, or RoE authorization gate lacks an explicit match, deny/fail safely instead of falling open.
3. **Quote and canonicalize:** In Bash scripts, double-quote `"$var"`, capture command outputs cleanly before comparing, and isolate tests inside `mktemp -d` with cleanup `trap` handlers.
4. **Verify Red -> Green:** Confirm `0-student_files/unit-03/test_lab.py` and `test_bash_lab.sh` FAIL before coding, then engineer minimal pure-stdlib fixes until 100% GREEN.

---

## 4. Lesson 03.4 Review: Canonical Vocabulary & Concepts Glossary

Study every core term below using active recall, printed flashcards, or `python3 tools/flashcard_drill.py --unit 03`:

| Term / Concept | Technical Definition & Operational Significance | Bloom's | Cert Tag | Topic |
|---|---|---|---|---|
| `Standard File Descriptors 0, 1, 2` | 0 = stdin (keyboard/input), 1 = stdout (normal output), 2 = stderr (error messages). | L1 Remember | `Shell-Bash` | Streams |
| `chmod rwx Numeric Values` | r (read) = 4, w (write) = 2, x (execute / dir cd) = 1. | L1 Remember | `Shell-Bash` | Permissions |
| `Directory x (Execute) Bit Meaning` | Allows traversing (`cd` into) a directory and accessing known filenames inside. | L2 Understand | `RHCSA` | Permissions |
| `4xxx setuid Bit` | Executes binary with the file owner's Effective UID (e.g. `/usr/bin/passwd` = 4755, `rws`). | L2 Understand | `RHCSA` | Special Bits |
| `2xxx setgid on Directory` | Mode `2770`: new files created inside automatically inherit the directory's group owner. | L2 Understand | `RHCSA` | Special Bits |
| `1xxx Sticky Bit (`/tmp` = 1777)` | In shared writable directories (`drwxrwxrwt`), only file owner, dir owner, or root can delete/rename files. | L2 Understand | `RHCSA` | Special Bits |
| `POSIX Precedence Trap (`0040`)` | Linux matches Owner -> Group -> Other in order and STOPS; owner with `0` gets denied even if in group. | L4 Analyze | `RHCSA` | Permissions |
| `Hard Link vs Symbolic (Soft) Link` | Hard link shares exact inode on same filesystem (survives deleting original name); symlink points to path string. | L2 Understand | `RHCSA` | File Systems |
| ``> file 2>&1` vs `2>&1 > file`` | Put `> file` FIRST so stdout redirects to file, then `2>&1` points stderr to stdout's target file. | L3 Apply | `Shell-Bash` | Redirection |
| `Why `sort` Before `uniq`?` | `uniq` only collapses ADJACENT duplicate lines; unsorted duplicates stay uncounted. | L2 Understand | `Shell-Bash` | Text Pipelines |
| `Command Substitution `$(cmd)`` | Captures stdout of `cmd` as text; preferred over legacy backticks because it nests cleanly. | L1 Remember | `Shell-Bash` | Substitution |
| `Process Substitution `<(cmd)`` | Exposes command output as a temporary named pipe / `/dev/fd` file path (e.g. `diff <(cmd1) <(cmd2)`). | L3 Apply | `Shell-Bash` | Substitution |
| ``umask 027` Default File Mode` | Files start at 666 minus 027 bits = `640` (rw-r-----); dirs start at 777 minus 027 = `750`. | L3 Apply | `RHCSA` | Permissions |
| ``find /var/log -type f -perm -0002`` | Locates regular files that are world-writable (potential tampering risk). | L3 Apply | `Shell-Bash` | Search |
| ``cut` vs `awk` Column Extraction` | `cut -d:` splits single-char delimiters; `awk` splits variable whitespace and supports conditions. | L2 Understand | `Shell-Bash` | Text Transform |
| ``tr '[:lower:]' '[:upper:]'`` | Character-by-character translation (like lower-to-upper or squeezing spaces) on stdin. | L1 Remember | `Shell-Bash` | Text Transform |
| ``sed 's/old/new/g'`` | Stream editor replacing regex patterns across lines without opening an interactive editor. | L2 Understand | `Shell-Bash` | Text Transform |
| `Wildcard `*` vs `?` vs `[...]` vs `{a,b}`` | `*` matches 0+ chars, `?` matches 1 char, `[a-z]` matches 1 char in set, `{a,b}` expands brace lists. | L1 Remember | `Shell-Bash` | Wildcards |
| `FHS `/etc`, `/var/log`, `/bin`, `/tmp`` | `/etc` configs, `/var/log` logs, `/bin`/`/usr/bin` binaries, `/tmp` sticky temporary space. | L1 Remember | `RHCSA` | Filesystem Hierarchy |
| ``man 5 passwd` Section Number` | Section 1 = user commands; Section 5 = config file formats; Section 8 = sysadmin commands. | L2 Understand | `RHCSA` | Help Systems |
| ``chown alice:secops file`` | Changes both owning user (`alice`) and owning group (`secops`) simultaneously. | L1 Remember | `Shell-Bash` | Ownership |
| ``head -n 20` vs `tail -n 20 -f`` | `head` prints top lines; `tail -f` continuously follows live appended log lines. | L1 Remember | `Shell-Bash` | View & Search |
| ``less` Navigation & Search` | Paged file viewer supporting `/pattern` forward search, `n` next match, and `q` quit. | L1 Remember | `Shell-Bash` | View & Search |
| `Dash vs Bash vs Zsh vs PowerShell` | `dash` is fast minimal POSIX `/bin/sh`; `bash` adds arrays/[[ ]]; `zsh` default macOS shell; PowerShell passes objects. | L2 Understand | `Shell-Bash` | Popular Shells |

---

## 5. Tiered Bug Hunt: What Fails in Real Operations

> **Expanding Brain Meme — POSIX Permissions**  
> - *Naive / Broken Habit:* Running `chmod 777` on everything because 'it stopped working'.  
> - *Cyber-First Engineering Standard:* Understanding owner-first precedence (`0040` blocks owner), least-privilege `0640`/`0750`, and `1777` sticky bit on `/tmp`.

### Tier 1 — Redirection Ordering Trap (`2>&1 > file`)

```text
grep ERROR /var/log/app.log 2>&1 > errors.txt
```

> **Root Cause & Fix:** Redirection evaluates left-to-right! Put `> errors.txt 2>&1` so stdout points to the file FIRST, then stderr joins it.

### Tier 2 — POSIX Owner-First Precedence Trap

```text
chmod 0040 report.txt  # Assuming owner alice inherits group r-- permissions
```

> **Root Cause & Fix:** Linux checks Owner bits FIRST when actor == owner; `0` owner bits deny `alice` immediately without checking group bits.

### Tier 3 — Dangerous `chmod -R 777` on Shared Web Root

```text
chmod -R 777 /var/www/html
```

> **Root Cause & Fix:** Gives every local user/compromised daemon write+exec privileges over web assets; use `0750`/`0640` with proper group ownership.

---

## 6. Paper-First Computation & Verification Bridge

Before touching your keyboard for automated grading, complete [handwritten-worksheet.md](./handwritten/handwritten-worksheet.md) cleanly on paper, then prove your paper work in Python via [handwritten_check.py](../0-student_files/unit-03/handwritten_check.py) and `python3 tools/check_handwritten.py --unit 03`.

- **Question 1 Drill:** Convert `-rwxr-x---` into 4-digit octal (`____`) and `drwxrwxrwt` into 4-digit octal (`____`).
- **Question 2 Drill:** A file owned by `alice:devs` has mode `0040`. Can `alice` read it? Answer `True` or `False` and state why.
- **Question 3 Drill:** Trace the pipeline: `grep AUTH_FAIL auth.log | awk '{print $3}' | sort | uniq -c | sort -nr` — explain what each of the 5 stages outputs.

---

## 7. Hands-On TDD Lab, Bash Automation & Applied Cases (`.5`)

Run the Red -> Green workflow inside our offline-safe workspace (`0-student_files/unit-03/`):

```bash
python3 03-Shell-Bash-Navigation-Permissions-and-Pipes/02-POSIX-Permissions-Ownership-Links-and-Wildcards/code/lesson_demo.py
bash 03-Shell-Bash-Navigation-Permissions-and-Pipes/03-Streams-Pipes-Redirection-and-Text-Filters/code/lesson_demo.sh
python3 -m unittest 0-student_files/unit-03/test_lab.py -v && bash 0-student_files/unit-03/test_bash_lab.sh
```

### Applied Studio Cases (`case1`–`case4` for Lesson `.5`)

- **`case1` — POSIX Permission Precedence Auditor:** Verify owner/group/other + special bits (`4xxx`/`2xxx`/`1xxx`) across synthetic file trees.
- **`case2` — 2 AM SSH Brute-Force Pipeline:** Filter `AUTH_FAIL` IP frequencies via `grep | awk | sort | uniq -c | sort -nr`.
- **`case3` — World-Writable & SUID Risk Scanner:** Detect unstickied world-writable files and rogue SUID executables.
- **`case4` — Hard-Link vs Symlink Forensic Lab:** Trace inode preservation across hard links vs dangling symlinks.

---

## 8. Safety, Ethics & Assessment Checkpoints

All labs follow [Lab Safety & Ethics Charter](../0-documentation/lab-safety-and-ethics-charter.md) inside isolated offline sandboxes with zero external network probes. Confirm mastery via [Quiz 1](./quizzes/quiz-1-concepts.md), [Quiz 2](./quizzes/quiz-2-application.md), the [50-Question Summative Exam](./quizzes/unit-test-50.md), and the [Book Chapter](../books/manuscripts/vol-01/ch-03-unit-03.md).
