# Chapter 3: Shell & Bash Fundamentals: CLI Navigation, Permissions & Pipes

> **Course:** ITS/CIS 101 · Year 1 Semester 1 · **Pacing:** 55 Hours (22 Classroom / 33 Lab)  
> **Standards:** shell-bash.pdf (Intro, Shell Fundamentals, Permissions, Redirects/Pipes, Working with Text, Wildcards) · RH124 U1–5, U7

## Opening Case & Architecture

An administrator sets mode `0040` on a report owned by `alice:devs`, assuming Alice can still read it through her group—and locks Alice out while letting Bob read it! Ten minutes later, `auth.log` balloons to 40,000 lines during a brute-force attack. Tonight you master POSIX permissions, streams, and one-line Unix pipelines.

:::meme
**Expanding Brain Meme — POSIX Permissions**  
- *Broken Approach:* Running `chmod 777` on everything because 'it stopped working'.  
- *Engineering Standard:* Understanding owner-first precedence (`0040` blocks owner), least-privilege `0640`/`0750`, and `1777` sticky bit on `/tmp`.
:::

## Lessons Overview

- **3.1 — Popular Shells, FHS Hierarchy, Navigation, Aliases & Help (`man`/`info`):** Compare bash/zsh/dash/fish/PowerShell, navigate absolute vs relative paths, use tab completion/history, and query `man` & `info`.
- **3.2 — POSIX `rwx` Permissions, `setuid`/`setgid`/`sticky`, `umask`, Links & Wildcards:** Convert symbolic/octal modes, trace owner-first precedence, manage hard vs symbolic links, and master `* ? [...] {...}` globs.
- **3.3 — Streams (`0/1/2`), Redirection, Pipes, Substitution & `grep`/`sed`/`awk`:** Combine `>`, `>>`, `2>`, `2>&1`, `|`, `$()`, `<()`, `grep`, `cut`, `tr`, `sed`, `awk`, `sort`, `uniq`, and `wc`.

:::hand-and-proof
### Paper-First Computation & Trace Exercise
1. Convert `-rwxr-x---` into 4-digit octal (`____`) and `drwxrwxrwt` into 4-digit octal (`____`).
2. A file owned by `alice:devs` has mode `0040`. Can `alice` read it? Answer `True` or `False` and state why.
3. Trace the pipeline: `grep AUTH_FAIL auth.log | awk '{print $3}' | sort | uniq -c | sort -nr` — explain what each of the 5 stages outputs.
4. **Trace/Refactor:** Given a default file creation mask `0666` and `umask = 027`, compute the exact octal permissions of a newly created file (`______`) and verify `0o666 & ~umask`.
5. **Proof/Rationale:** Write a 2-column proof distinguishing **hard links** (`ln`) from **symbolic/soft links** (`ln -s`) when the original file is deleted or moved across filesystems.
:::

:::bug-hunt
### Tiered Debugging Challenges
1. **Tier 1 — Redirection Ordering Trap (`2>&1 > file`):** `grep ERROR /var/log/app.log 2>&1 > errors.txt` — Redirection evaluates left-to-right! Put `> errors.txt 2>&1` so stdout points to the file FIRST, then stderr joins it.
2. **Tier 2 — POSIX Owner-First Precedence Trap:** `chmod 0040 report.txt  # Assuming owner alice inherits group r-- permissions` — Linux checks Owner bits FIRST when actor == owner; `0` owner bits deny `alice` immediately without checking group bits.
3. **Tier 3 — Dangerous `chmod -R 777` on Shared Web Root:** `chmod -R 777 /var/www/html` — Gives every local user/compromised daemon write+exec privileges over web assets; use `0750`/`0640` with proper group ownership.
:::

## Canonical Terminology Reference

| Term | Operational Meaning | Cert / Standard |
|---|---|---|
| `Standard File Descriptors 0, 1, 2` | 0 = stdin (keyboard/input), 1 = stdout (normal output), 2 = stderr (error messages). | `Shell-Bash` |
| `chmod rwx Numeric Values` | r (read) = 4, w (write) = 2, x (execute / dir cd) = 1. | `Shell-Bash` |
| `Directory x (Execute) Bit Meaning` | Allows traversing (`cd` into) a directory and accessing known filenames inside. | `RHCSA` |
| `4xxx setuid Bit` | Executes binary with the file owner's Effective UID (e.g. `/usr/bin/passwd` = 4755, `rws`). | `RHCSA` |
| `2xxx setgid on Directory` | Mode `2770`: new files created inside automatically inherit the directory's group owner. | `RHCSA` |
| `1xxx Sticky Bit (`/tmp` = 1777)` | In shared writable directories (`drwxrwxrwt`), only file owner, dir owner, or root can delete/rename files. | `RHCSA` |
| `POSIX Precedence Trap (`0040`)` | Linux matches Owner -> Group -> Other in order and STOPS; owner with `0` gets denied even if in group. | `RHCSA` |
| `Hard Link vs Symbolic (Soft) Link` | Hard link shares exact inode on same filesystem (survives deleting original name); symlink points to path string. | `RHCSA` |
| ``> file 2>&1` vs `2>&1 > file`` | Put `> file` FIRST so stdout redirects to file, then `2>&1` points stderr to stdout's target file. | `Shell-Bash` |
| `Why `sort` Before `uniq`?` | `uniq` only collapses ADJACENT duplicate lines; unsorted duplicates stay uncounted. | `Shell-Bash` |
| `Command Substitution `$(cmd)`` | Captures stdout of `cmd` as text; preferred over legacy backticks because it nests cleanly. | `Shell-Bash` |
| `Process Substitution `<(cmd)`` | Exposes command output as a temporary named pipe / `/dev/fd` file path (e.g. `diff <(cmd1) <(cmd2)`). | `Shell-Bash` |
| ``umask 027` Default File Mode` | Files start at 666 minus 027 bits = `640` (rw-r-----); dirs start at 777 minus 027 = `750`. | `RHCSA` |
| ``find /var/log -type f -perm -0002`` | Locates regular files that are world-writable (potential tampering risk). | `Shell-Bash` |
| ``cut` vs `awk` Column Extraction` | `cut -d:` splits single-char delimiters; `awk` splits variable whitespace and supports conditions. | `Shell-Bash` |
| ``tr '[:lower:]' '[:upper:]'`` | Character-by-character translation (like lower-to-upper or squeezing spaces) on stdin. | `Shell-Bash` |
| ``sed 's/old/new/g'`` | Stream editor replacing regex patterns across lines without opening an interactive editor. | `Shell-Bash` |
| `Wildcard `*` vs `?` vs `[...]` vs `{a,b}`` | `*` matches 0+ chars, `?` matches 1 char, `[a-z]` matches 1 char in set, `{a,b}` expands brace lists. | `Shell-Bash` |
| `FHS `/etc`, `/var/log`, `/bin`, `/tmp`` | `/etc` configs, `/var/log` logs, `/bin`/`/usr/bin` binaries, `/tmp` sticky temporary space. | `RHCSA` |
| ``man 5 passwd` Section Number` | Section 1 = user commands; Section 5 = config file formats; Section 8 = sysadmin commands. | `RHCSA` |
| ``chown alice:secops file`` | Changes both owning user (`alice`) and owning group (`secops`) simultaneously. | `Shell-Bash` |
| ``head -n 20` vs `tail -n 20 -f`` | `head` prints top lines; `tail -f` continuously follows live appended log lines. | `Shell-Bash` |
| ``less` Navigation & Search` | Paged file viewer supporting `/pattern` forward search, `n` next match, and `q` quit. | `Shell-Bash` |
| `Dash vs Bash vs Zsh vs PowerShell` | `dash` is fast minimal POSIX `/bin/sh`; `bash` adds arrays/[[ ]]; `zsh` default macOS shell; PowerShell passes objects. | `Shell-Bash` |

## Student Lab & Verification Checkpoint

Review full worked notes in [Unit 03 Chapter](../../../03-Shell-Bash-Navigation-Permissions-and-Pipes/readme.md), verify all code safely offline in [Student Walkthrough](../../../0-student_files/unit-03/STUDENT_WALKTHROUGH.md), and uphold the [Lab Safety & Ethics Charter](../../../0-documentation/lab-safety-and-ethics-charter.md).

:::metacognition
- Which invariant in Unit 03 can fail silently even when syntax checks look clean?
- How do your Python unit assertions and Bash `set -euo pipefail` guards prove correctness without manual guesswork?
:::

:::teacher
### Teacher's Edition Notes, Facilitation & Diagnostic Key
- **Pacing Note:** Spend minimum 30 minutes on paper worksheet drills (`Convert `-rwxr-x---` into 4-digit octal (`____`) and `drwxrwxrwt` into 4-digit octal (`____`).`) before opening terminals.
- **Socratic Prompt:** Ask students why `Tier 1 — Redirection Ordering Trap (`2>&1 > file`)` passes naive visual inspection yet fails automated verification.
- **Sample Mastery Exam Answers (Q1–Q5 Preview):**
- **Q1:** `A` (L1, `Shell-Bash`) — pwd prints the working directory.
- **Q2:** `D` (L1, `Shell-Bash`) — touch creates empty files or updates mtime.
- **Q3:** `D` (L1, `Shell-Bash`) — 0=stdin, 1=stdout, 2=stderr.
- **Q4:** `D` (L1, `Shell-Bash`) — r=4, w=2, x=1.
- **Q5:** `A` (L1, `Shell-Bash`) — w=2.
- Full 50-question key: `03-Shell-Bash-Navigation-Permissions-and-Pipes/quizzes/unit-test-50-answer-key.md`.
:::
