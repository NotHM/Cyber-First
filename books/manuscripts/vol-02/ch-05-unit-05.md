# Chapter 5: Linux Identities, Processes, Services, OpenSSH & Packages

> **Course:** ITS/CIS 102 · Year 1 Semester 2 · **Pacing:** 55 Hours (22 Classroom / 33 Lab)  
> **Standards:** RH124 (U6, U8–U12, U14) -> RHCSA EX200 · shell-bash.pdf System Admin (Process/Packages/SSH)

## Opening Case & Architecture

During a morning audit on an enterprise Red Hat server, `top` shows an unknown process pegged at 96% CPU, `sshd` logs 14,000 failed root password guesses overnight, and `/etc/passwd` reveals a hidden `backdoor` user with UID `0`. Today you lock down Linux identities, `systemd` services, OpenSSH keys, `nmcli`, and RPM/DNF packages.

:::meme
**Two Buttons Meme — SSH Hardening**  
- *Broken Approach:* Leaving `PermitRootLogin yes` and `PasswordAuthentication yes` open on port 22.  
- *Engineering Standard:* Enforcing Ed25519 keys, `PermitRootLogin no`, `PasswordAuthentication no`, `MaxAuthTries 3`, and scoped `sudo`.
:::

## Lessons Overview

- **5.1 — Local Users, Groups, `/etc/passwd` & `/etc/shadow`, `chage` & `sudo`:** Create/lock users and groups, inspect `/etc/shadow` hashes, enforce password aging (`chage`), and configure least-privilege `visudo`.
- **5.2 — Process Management (`ps`/`top`/`kill`/`jobs`) & `systemd` (`systemctl`):** Inspect CPU/load averages, manage foreground/background jobs (`bg`/`fg`/`nohup`), send `SIGTERM`/`SIGKILL`, and control `systemd` units.
- **5.3 — OpenSSH Key Auth & Hardening, `nmcli` Networking & RPM/DNF/APT:** Deploy Ed25519 keys, disable root/password SSH logins, inspect/configure NICs with `nmcli`, and manage packages via `dnf`/`rpm`/`apt`.

:::hand-and-proof
### Paper-First Computation & Trace Exercise
1. Name the root-only Linux file storing salted password hashes (`________`) vs. world-readable account metadata (`________`).
2. Which elliptic-curve SSH key algorithm (`________`) should replace legacy 1024-bit RSA keys?
3. Which group grants default `sudo` admin privilege on Red Hat Enterprise Linux (`______`) vs. Debian/Ubuntu (`____`)?
4. **Trace/Refactor:** Given `/etc/passwd` line `ops:x:1001:1001:Ops Admin:/home/ops:/bin/bash`, label fields `$1`..`$7` and write the `awk` filter listing only UID >= 1000 interactive users.
5. **Proof/Rationale:** Write a 2-column rationale proving why disabling `PermitRootLogin` and enforcing `sudo` beats shared `root` logins for accountability and least privilege.
:::

:::bug-hunt
### Tiered Debugging Challenges
1. **Tier 1 — Reloading SSHD Without Syntax Test (`sshd -t`):** `Edit /etc/ssh/sshd_config with typo `PermitRootLogins no` and restart sshd remotely` — A typo kills the SSH daemon on restart, locking out remote admins! Always run `sshd -t` before `systemctl reload sshd`.
2. **Tier 2 — Service Account With `/bin/bash` Interactive Shell:** `useradd svc_backup  # leaves /bin/bash instead of /sbin/nologin` — Compromised service accounts can spawn interactive shells; create daemons with `useradd -r -s /sbin/nologin`.
3. **Tier 3 — Rogue UID-0 Account & Passwordless `ALL=(ALL) NOPASSWD: ALL`:** `backdoor:x:0:0::/tmp:/bin/sh` — Any UID 0 user holds full root kernel powers regardless of username; audit `/etc/passwd` for non-root UID 0 and scope `visudo` commands.
:::

## Canonical Terminology Reference

| Term | Operational Meaning | Cert / Standard |
|---|---|---|
| ``/etc/passwd` vs `/etc/shadow`` | `/etc/passwd` holds public user metadata (7 colon fields); `/etc/shadow` locks salted password hashes for root only. | `RHCSA` |
| `UID 0 Meaning` | User ID 0 always represents the Linux superuser (root) regardless of username string. | `RHCSA` |
| ``/sbin/nologin` Shell` | Rejects interactive logins politely while allowing daemon/service accounts to own files and run services. | `RHCSA` |
| ``visudo` Safety Benefit` | Validates `/etc/sudoers` syntax before saving so a typo never breaks administrative `sudo` access. | `RHCSA` |
| ``chage -M 90 -E ... user`` | Configures password expiration policy (max age, warning days, lock date) for local Linux users. | `RHCSA` |
| ``usermod -aG wheel alice`` | Appends (`-a`) user `alice` to supplementary group `wheel` WITHOUT removing existing groups. | `RHCSA` |
| ``SIGTERM (15)` vs `SIGKILL (9)`` | `kill -15` requests graceful cleanup/flush before exit; `kill -9` terminates immediately via kernel. | `RHCSA` |
| `Job Control: `&`, `jobs`, `fg`, `bg`, `nohup`` | `&` starts background job; `jobs` lists; `fg`/`bg` resume; `nohup`/`disown` detach from SIGHUP on logout. | `Shell-Bash` |
| `Load Average (`uptime`)` | Three numbers (1, 5, 15 min) measuring average runnable + uninterruptible processes waiting for CPU/I/O. | `Shell-Bash` |
| ``systemctl enable --now sshd`` | Enables `sshd.service` at boot AND starts it immediately in one command. | `RHCSA` |
| ``sshd -t` Pre-Flight Check` | Validates `/etc/ssh/sshd_config` syntax cleanly before reloading `sshd` over a remote session. | `RHCSA` |
| ``ssh-keygen -t ed25519`` | Generates modern fast Curve25519 EdDSA SSH keypair (`~/.ssh/id_ed25519` + `.pub`). | `RHCSA` |
| ``~/.ssh/authorized_keys` Mode` | Must be mode `0600` inside `0700` `~/.ssh`, or `sshd` strict-modes rejects key login. | `RHCSA` |
| ``nmcli con show` & `nmcli con mod`` | Command-line NetworkManager client configuring persistent IP, DNS, and gateway connections. | `RHCSA` |
| ``/etc/hosts` vs DNS Resolution` | Local `/etc/hosts` overrides or supplements DNS hostname-to-IP lookups before DNS queries. | `RHCSA` |
| ``rpm -qf` vs `rpm -V`` | `rpm -qf /path` finds owning package; `rpm -V pkg` verifies cryptographic integrity/checksums of installed files. | `RHCSA` |
| ``dnf module enable`` | Selects a specific software version stream (e.g. Python/PostgreSQL/Node) within RHEL AppStream repos. | `RHCSA` |
| ``apt` vs `dnf`/`yum`` | `apt` manages `.deb` packages on Debian/Ubuntu; `dnf`/`yum` manage `.rpm` packages on RHEL/Fedora. | `Shell-Bash` |
| ``systemctl mask service`` | Links unit to `/dev/null` preventing even manual or dependency startup (stronger than `disable`). | `RHCSA` |
| ``ps aux` vs `top` / `htop`` | `ps aux` captures an instant snapshot; `top`/`htop` monitor live CPU/RAM processes continuously. | `Shell-Bash` |
| ``df -h` vs `du -sh`` | `df -h` shows mounted filesystem free/used space; `du -sh` totals directory tree disk usage. | `Shell-Bash` |
| ``free -m` Memory Output` | Reports physical RAM, buffers/page-cache, `available` memory, and swap usage. | `Shell-Bash` |
| ``passwd -l` vs `passwd -u`` | Locks (`-l`) or unlocks (`-u`) local user password authentication cleanly. | `RHCSA` |
| ``PermitRootLogin no`` | Blocks direct network logins as `root`, forcing operators through named `sudo` accounts for full audit logs. | `CompTIA-Sec+` |

## Student Lab & Verification Checkpoint

Review full worked notes in [Unit 05 Chapter](../../../05-Linux-Identities-Processes-SSH-and-Packages/readme.md), verify all code safely offline in [Student Walkthrough](../../../0-student_files/unit-05/STUDENT_WALKTHROUGH.md), and uphold the [Lab Safety & Ethics Charter](../../../0-documentation/lab-safety-and-ethics-charter.md).

:::metacognition
- Which invariant in Unit 05 can fail silently even when syntax checks look clean?
- How do your Python unit assertions and Bash `set -euo pipefail` guards prove correctness without manual guesswork?
:::

:::teacher
### Teacher's Edition Notes, Facilitation & Diagnostic Key
- **Pacing Note:** Spend minimum 30 minutes on paper worksheet drills (`Name the root-only Linux file storing salted password hashes (`________`) vs. world-readable account metadata (`________`).`) before opening terminals.
- **Socratic Prompt:** Ask students why `Tier 1 — Reloading SSHD Without Syntax Test (`sshd -t`)` passes naive visual inspection yet fails automated verification.
- **Sample Mastery Exam Answers (Q1–Q5 Preview):**
- **Q1:** `D` (L1, `RHCSA`) — `useradd -m` creates the account and home folder.
- **Q2:** `A` (L1, `RHCSA`) — Format: user:x:UID:GID:gecos:home:shell.
- **Q3:** `B` (L1, `RHCSA`) — sudo enforces policy and logs exact commands.
- **Q4:** `C` (L1, `Shell-Bash`) — top displays real-time process metrics.
- **Q5:** `C` (L1, `RHCSA`) — systemd runs as PID 1.
- Full 50-question key: `05-Linux-Identities-Processes-SSH-and-Packages/quizzes/unit-test-50-answer-key.md`.
:::
