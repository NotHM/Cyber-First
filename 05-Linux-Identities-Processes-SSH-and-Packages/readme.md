# Unit 05 — Linux Identities, Processes, Services, OpenSSH & Packages

> **Course:** ITS/CIS 102 · Year 1 Semester 2 · **Volume 2: Red Hat Linux Administration & CCNA Networking Foundations**  
> **Pacing:** 55 Hours (22 Classroom / 33 Lab)  
> **Certification & Roadmap Mapping:** RH124 (U6, U8–U12, U14) -> RHCSA EX200 · shell-bash.pdf System Admin (Process/Packages/SSH)

[Back to Curriculum Roadmap](../README.md) · [Unit Guide](./unit-guide.md) · [Setup Guide](./setup-guide.md) · [Paper Worksheet](./handwritten/handwritten-worksheet.md) · [Flashcards](./flashcards/unit-flashcards.md) · [Audiobook Script](./audiobook/unit-05-audiobook-script.md) · [50-Q Exam](./quizzes/unit-test-50.md) · [Student Starter Labs](../0-student_files/unit-05/STUDENT_WALKTHROUGH.md)

---

## 1. Opening Case Study: The Rogue UID-0 Account & The Brute-Forced SSH Bastion

During a morning audit on an enterprise Red Hat server, `top` shows an unknown process pegged at 96% CPU, `sshd` logs 14,000 failed root password guesses overnight, and `/etc/passwd` reveals a hidden `backdoor` user with UID `0`. Today you lock down Linux identities, `systemd` services, OpenSSH keys, `nmcli`, and RPM/DNF packages.

Why does this matter? Because in production cybersecurity and enterprise IT, misconfigurations do not announce themselves politely. Every unit in **Cyber-First** teaches you the mental model FIRST, proves it on paper SECOND, automates verification in **Bash + Python 3** THIRD, and pressure-tests your judgment under Bloom's Level 4–5 incident scenarios!

```text
+-------------------------------------------------------------------------+
|               CYBER-FIRST UNIT 05 ENGINEERING WORKFLOW                 |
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
| `5.1` | [Local Users, Groups, `/etc/passwd` & `/etc/shadow`, `chage` & `sudo`](./01-Local-Users-Groups-Shadow-and-Sudo-Privilege/readme.md) | RHCSA RH124 U6 | [Plan](./01-Local-Users-Groups-Shadow-and-Sudo-Privilege/lesson-plan.md) · [Worksheet](./01-Local-Users-Groups-Shadow-and-Sudo-Privilege/student-lesson.md) · [Slides](./01-Local-Users-Groups-Shadow-and-Sudo-Privilege/slides/slides.md) |
| `5.2` | [Process Management (`ps`/`top`/`kill`/`jobs`) & `systemd` (`systemctl`)](./02-Process-Management-Job-Control-and-Systemd/readme.md) | RHCSA RH124 U8–9 · Shell-Bash | [Plan](./02-Process-Management-Job-Control-and-Systemd/lesson-plan.md) · [Worksheet](./02-Process-Management-Job-Control-and-Systemd/student-lesson.md) · [Slides](./02-Process-Management-Job-Control-and-Systemd/slides/slides.md) |
| `5.3` | [OpenSSH Key Auth & Hardening, `nmcli` Networking & RPM/DNF/APT](./03-OpenSSH-Hardening-nmcli-and-Package-Managers/readme.md) | RHCSA RH124 U10–12, U14 | [Plan](./03-OpenSSH-Hardening-nmcli-and-Package-Managers/lesson-plan.md) · [Worksheet](./03-OpenSSH-Hardening-nmcli-and-Package-Managers/student-lesson.md) · [Slides](./03-OpenSSH-Hardening-nmcli-and-Package-Managers/slides/slides.md) |
| `5.4` | [Unit 05 Review, Vocabulary Terms, Bug Hunt & RH124 Check](./04-Review-Terms-Bug-Hunt-and-Standards-Check/readme.md) | RHCSA RH124 Review | [Plan](./04-Review-Terms-Bug-Hunt-and-Standards-Check/lesson-plan.md) · [Worksheet](./04-Review-Terms-Bug-Hunt-and-Standards-Check/student-lesson.md) · [Slides](./04-Review-Terms-Bug-Hunt-and-Standards-Check/slides/slides.md) |
| `5.5` | [Applied Cases (case1–case4) & Linux Bastion Verifier Demo Day](./05-Studio-Projects-Cases-and-Demo-Day/readme.md) | RHCSA Capstone | [Plan](./05-Studio-Projects-Cases-and-Demo-Day/lesson-plan.md) · [Worksheet](./05-Studio-Projects-Cases-and-Demo-Day/student-lesson.md) · [Slides](./05-Studio-Projects-Cases-and-Demo-Day/slides/slides.md) |

---

## 3. Core Engineering Lessons (`.1`–`.3`) Deep Dive

### Lesson 5.1 — Local Users, Groups, `/etc/passwd` & `/etc/shadow`, `chage` & `sudo`

**Standards:** `RHCSA RH124 U6`  
**Summary:** Create/lock users and groups, inspect `/etc/shadow` hashes, enforce password aging (`chage`), and configure least-privilege `visudo`.

When engineers skip foundational mental models in `Local Users, Groups, `/etc/passwd` & `/etc/shadow`, `chage` & `sudo``, outages and breaches trace directly back to unverified assumptions. Always begin by classifying boundaries cleanly: identify inputs, trust zones, privilege requirements, and deterministic failure modes before running production changes.

#### Worked Mental-Model Check (5.1)
1. State the exact invariant or specification governing `Local Users, Groups, `/etc/passwd` & `/etc/shadow`, `chage` & `sudo``.
2. Verify edge inputs by hand before writing scripts or commands.
3. Log outputs with explicit verification criteria so configuration drift is caught automatically.

### Lesson 5.2 — Process Management (`ps`/`top`/`kill`/`jobs`) & `systemd` (`systemctl`)

**Standards:** `RHCSA RH124 U8–9 · Shell-Bash`  
**Summary:** Inspect CPU/load averages, manage foreground/background jobs (`bg`/`fg`/`nohup`), send `SIGTERM`/`SIGKILL`, and control `systemd` units.

Building resilient systems means designing defensively at the boundary. In Lesson `5.2`, you analyze how real implementations isolate faults, enforce least privilege, and validate inputs deterministically across filesystems, network packets, or access policies.

#### Line-by-Line Demo Inspection (`5.2`)

```python
print("[Unit 05 Worked Demo] /etc/passwd Parser Summary")
line = "secops:x:1002:1002:SecOps Admin:/home/secops:/bin/bash"
u, _, uid, gid, _, home, sh = line.split(":")
print(f"user={u} uid={uid} interactive={sh not in ('/sbin/nologin', '/bin/false')}")
```

And the companion strict Bash safeguard pattern:

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 05 Bash Demo] SSH Bastion Config Lint"
printf "PermitRootLogin no\nPasswordAuthentication no\n" | grep -q "^PermitRootLogin no$" && echo "Root SSH Disabled"
```

### Lesson 5.3 — OpenSSH Key Auth & Hardening, `nmcli` Networking & RPM/DNF/APT

**Standards:** `RHCSA RH124 U10–12, U14`  
**Summary:** Deploy Ed25519 keys, disable root/password SSH logins, inspect/configure NICs with `nmcli`, and manage packages via `dnf`/`rpm`/`apt`.

Every security control must be **observable and testable**. A rule or configuration that exists only in documentation fails under real load; automating checks cleanly in Python `unittest` and POSIX `bash` scripts guarantees repeatable baseline verification across laptops, VMs, and CI/CD pipelines.

### Security Architecture & Verification Matrix (`Confidentiality · Integrity · Availability`)

| Pillar | What Unit 05 Protects | How We Verify Automatically |
|---|---|---|
| **Confidentiality** | Least-privilege boundaries, restricted data access, encrypted transport/storage | Policy assertion tests + negative unauthorized-access test cases |
| **Integrity** | Deterministic syntax, checksum/hash checks, strict error-handling flags | `set -euo pipefail`, `bash -n`, immutable digest/order assertions |
| **Availability** | Fail-closed input validation, redundancy failover, clean cleanup on exit | Edge boundary inputs + `trap` sandbox isolation + recovery SLAs |

### Step-by-Step Line-by-Line Code & Lab Strategy

1. **Inspect inputs and types first:** Never trust unvalidated filenames, IPs, ports, or config lines; reject missing keys or out-of-range fields cleanly with `ValueError` or non-zero Bash status.
2. **Enforce fail-closed defaults:** When an access check, trunk audit, firewall ACL, or RoE authorization gate lacks an explicit match, deny/fail safely instead of falling open.
3. **Quote and canonicalize:** In Bash scripts, double-quote `"$var"`, capture command outputs cleanly before comparing, and isolate tests inside `mktemp -d` with cleanup `trap` handlers.
4. **Verify Red -> Green:** Confirm `0-student_files/unit-05/test_lab.py` and `test_bash_lab.sh` FAIL before coding, then engineer minimal pure-stdlib fixes until 100% GREEN.

---

## 4. Lesson 05.4 Review: Canonical Vocabulary & Concepts Glossary

Study every core term below using active recall, printed flashcards, or `python3 tools/flashcard_drill.py --unit 05`:

| Term / Concept | Technical Definition & Operational Significance | Bloom's | Cert Tag | Topic |
|---|---|---|---|---|
| ``/etc/passwd` vs `/etc/shadow`` | `/etc/passwd` holds public user metadata (7 colon fields); `/etc/shadow` locks salted password hashes for root only. | L1 Remember | `RHCSA` | Identity |
| `UID 0 Meaning` | User ID 0 always represents the Linux superuser (root) regardless of username string. | L2 Understand | `RHCSA` | Identity |
| ``/sbin/nologin` Shell` | Rejects interactive logins politely while allowing daemon/service accounts to own files and run services. | L2 Understand | `RHCSA` | Identity |
| ``visudo` Safety Benefit` | Validates `/etc/sudoers` syntax before saving so a typo never breaks administrative `sudo` access. | L2 Understand | `RHCSA` | Privilege |
| ``chage -M 90 -E ... user`` | Configures password expiration policy (max age, warning days, lock date) for local Linux users. | L3 Apply | `RHCSA` | Passwords |
| ``usermod -aG wheel alice`` | Appends (`-a`) user `alice` to supplementary group `wheel` WITHOUT removing existing groups. | L3 Apply | `RHCSA` | Groups |
| ``SIGTERM (15)` vs `SIGKILL (9)`` | `kill -15` requests graceful cleanup/flush before exit; `kill -9` terminates immediately via kernel. | L2 Understand | `RHCSA` | Processes |
| `Job Control: `&`, `jobs`, `fg`, `bg`, `nohup`` | `&` starts background job; `jobs` lists; `fg`/`bg` resume; `nohup`/`disown` detach from SIGHUP on logout. | L2 Understand | `Shell-Bash` | Job Control |
| `Load Average (`uptime`)` | Three numbers (1, 5, 15 min) measuring average runnable + uninterruptible processes waiting for CPU/I/O. | L2 Understand | `Shell-Bash` | Monitoring |
| ``systemctl enable --now sshd`` | Enables `sshd.service` at boot AND starts it immediately in one command. | L3 Apply | `RHCSA` | Systemd |
| ``sshd -t` Pre-Flight Check` | Validates `/etc/ssh/sshd_config` syntax cleanly before reloading `sshd` over a remote session. | L2 Understand | `RHCSA` | OpenSSH |
| ``ssh-keygen -t ed25519`` | Generates modern fast Curve25519 EdDSA SSH keypair (`~/.ssh/id_ed25519` + `.pub`). | L3 Apply | `RHCSA` | OpenSSH |
| ``~/.ssh/authorized_keys` Mode` | Must be mode `0600` inside `0700` `~/.ssh`, or `sshd` strict-modes rejects key login. | L4 Analyze | `RHCSA` | OpenSSH |
| ``nmcli con show` & `nmcli con mod`` | Command-line NetworkManager client configuring persistent IP, DNS, and gateway connections. | L3 Apply | `RHCSA` | Networking |
| ``/etc/hosts` vs DNS Resolution` | Local `/etc/hosts` overrides or supplements DNS hostname-to-IP lookups before DNS queries. | L2 Understand | `RHCSA` | Networking |
| ``rpm -qf` vs `rpm -V`` | `rpm -qf /path` finds owning package; `rpm -V pkg` verifies cryptographic integrity/checksums of installed files. | L3 Apply | `RHCSA` | Packages |
| ``dnf module enable`` | Selects a specific software version stream (e.g. Python/PostgreSQL/Node) within RHEL AppStream repos. | L2 Understand | `RHCSA` | Packages |
| ``apt` vs `dnf`/`yum`` | `apt` manages `.deb` packages on Debian/Ubuntu; `dnf`/`yum` manage `.rpm` packages on RHEL/Fedora. | L1 Remember | `Shell-Bash` | Packages |
| ``systemctl mask service`` | Links unit to `/dev/null` preventing even manual or dependency startup (stronger than `disable`). | L2 Understand | `RHCSA` | Systemd |
| ``ps aux` vs `top` / `htop`` | `ps aux` captures an instant snapshot; `top`/`htop` monitor live CPU/RAM processes continuously. | L1 Remember | `Shell-Bash` | Monitoring |
| ``df -h` vs `du -sh`` | `df -h` shows mounted filesystem free/used space; `du -sh` totals directory tree disk usage. | L2 Understand | `Shell-Bash` | Monitoring |
| ``free -m` Memory Output` | Reports physical RAM, buffers/page-cache, `available` memory, and swap usage. | L1 Remember | `Shell-Bash` | Monitoring |
| ``passwd -l` vs `passwd -u`` | Locks (`-l`) or unlocks (`-u`) local user password authentication cleanly. | L1 Remember | `RHCSA` | Identity |
| ``PermitRootLogin no`` | Blocks direct network logins as `root`, forcing operators through named `sudo` accounts for full audit logs. | L2 Understand | `CompTIA-Sec+` | OpenSSH |

---

## 5. Tiered Bug Hunt: What Fails in Real Operations

> **Two Buttons Meme — SSH Hardening**  
> - *Naive / Broken Habit:* Leaving `PermitRootLogin yes` and `PasswordAuthentication yes` open on port 22.  
> - *Cyber-First Engineering Standard:* Enforcing Ed25519 keys, `PermitRootLogin no`, `PasswordAuthentication no`, `MaxAuthTries 3`, and scoped `sudo`.

### Tier 1 — Reloading SSHD Without Syntax Test (`sshd -t`)

```text
Edit /etc/ssh/sshd_config with typo `PermitRootLogins no` and restart sshd remotely
```

> **Root Cause & Fix:** A typo kills the SSH daemon on restart, locking out remote admins! Always run `sshd -t` before `systemctl reload sshd`.

### Tier 2 — Service Account With `/bin/bash` Interactive Shell

```text
useradd svc_backup  # leaves /bin/bash instead of /sbin/nologin
```

> **Root Cause & Fix:** Compromised service accounts can spawn interactive shells; create daemons with `useradd -r -s /sbin/nologin`.

### Tier 3 — Rogue UID-0 Account & Passwordless `ALL=(ALL) NOPASSWD: ALL`

```text
backdoor:x:0:0::/tmp:/bin/sh
```

> **Root Cause & Fix:** Any UID 0 user holds full root kernel powers regardless of username; audit `/etc/passwd` for non-root UID 0 and scope `visudo` commands.

---

## 6. Paper-First Computation & Verification Bridge

Before touching your keyboard for automated grading, complete [handwritten-worksheet.md](./handwritten/handwritten-worksheet.md) cleanly on paper, then prove your paper work in Python via [handwritten_check.py](../0-student_files/unit-05/handwritten_check.py) and `python3 tools/check_handwritten.py --unit 05`.

- **Question 1 Drill:** Name the root-only Linux file storing salted password hashes (`________`) vs. world-readable account metadata (`________`).
- **Question 2 Drill:** Which elliptic-curve SSH key algorithm (`________`) should replace legacy 1024-bit RSA keys?
- **Question 3 Drill:** Which group grants default `sudo` admin privilege on Red Hat Enterprise Linux (`______`) vs. Debian/Ubuntu (`____`)?

---

## 7. Hands-On TDD Lab, Bash Automation & Applied Cases (`.5`)

Run the Red -> Green workflow inside our offline-safe workspace (`0-student_files/unit-05/`):

```bash
python3 05-Linux-Identities-Processes-SSH-and-Packages/01-Local-Users-Groups-Shadow-and-Sudo-Privilege/code/lesson_demo.py
bash 05-Linux-Identities-Processes-SSH-and-Packages/03-OpenSSH-Hardening-nmcli-and-Package-Managers/code/lesson_demo.sh
python3 -m unittest 0-student_files/unit-05/test_lab.py -v && bash 0-student_files/unit-05/test_bash_lab.sh
```

### Applied Studio Cases (`case1`–`case4` for Lesson `.5`)

- **`case1` — Linux Account & UID-0 Auditor:** Scan `/etc/passwd` fixtures for rogue UID-0 users and unexpected interactive service shells.
- **`case2` — OpenSSH Bastion Config Linter:** Verify `PermitRootLogin no`, `PasswordAuthentication no`, `PubkeyAuthentication yes`, and `MaxAuthTries`.
- **`case3` — Systemd & High-CPU Process Triager:** Rank runaway processes by CPU% and separate `active/running` vs `failed` units.
- **`case4` — RPM/DNF & nmcli Ops Runbook:** Document repeatable package verification (`rpm -V`) and static interface config (`nmcli`).

---

## 8. Safety, Ethics & Assessment Checkpoints

All labs follow [Lab Safety & Ethics Charter](../0-documentation/lab-safety-and-ethics-charter.md) inside isolated offline sandboxes with zero external network probes. Confirm mastery via [Quiz 1](./quizzes/quiz-1-concepts.md), [Quiz 2](./quizzes/quiz-2-application.md), the [50-Question Summative Exam](./quizzes/unit-test-50.md), and the [Book Chapter](../books/manuscripts/vol-02/ch-05-unit-05.md).
