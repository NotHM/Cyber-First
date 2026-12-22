# Unit 06 — Linux Automation, Logging, Storage, SELinux, Firewalld & Containers

> **Course:** ITS/CIS 102 · Year 1 Semester 2 · **Volume 2: Red Hat Linux Administration & CCNA Networking Foundations**  
> **Pacing:** 60 Hours (24 Classroom / 36 Lab)  
> **Certification & Roadmap Mapping:** RH124 (U13, U15) + RH134 (U2–14) -> RHCSA EX200 · shell-bash.pdf Task Scheduling & Compression

[Back to Curriculum Roadmap](../README.md) · [Unit Guide](./unit-guide.md) · [Setup Guide](./setup-guide.md) · [Paper Worksheet](./handwritten/handwritten-worksheet.md) · [Flashcards](./flashcards/unit-flashcards.md) · [Audiobook Script](./audiobook/unit-06-audiobook-script.md) · [50-Q Exam](./quizzes/unit-test-50.md) · [Student Starter Labs](../0-student_files/unit-06/STUDENT_WALKTHROUGH.md)

---

## 1. Opening Case Study: The Broken Web Root Context & The Vanished Reboot Logs

An engineer moves a custom HTML directory from `/home/dev/site` to `/var/www/html`, opens port 443, and still hits `403 Forbidden`—then reboots the server and discovers `journalctl` wiped every trace of what happened! Today you conquer `cron`/timers, `journald`/NTP forensics, storage/NFS, boot recovery, SELinux contexts, `firewalld`, and rootless containers.

Why does this matter? Because in production cybersecurity and enterprise IT, misconfigurations do not announce themselves politely. Every unit in **Cyber-First** teaches you the mental model FIRST, proves it on paper SECOND, automates verification in **Bash + Python 3** THIRD, and pressure-tests your judgment under Bloom's Level 4–5 incident scenarios!

```text
+-------------------------------------------------------------------------+
|               CYBER-FIRST UNIT 06 ENGINEERING WORKFLOW                 |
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
| `6.1` | [Scheduling (`at`, `cron`, `systemd.timer`), `tar`/`rsync` & `tuned`/`nice`](./01-Cron-Systemd-Timers-Archiving-and-Tuning/readme.md) | RHCSA RH134 U2, U4–5 | [Plan](./01-Cron-Systemd-Timers-Archiving-and-Tuning/lesson-plan.md) · [Worksheet](./01-Cron-Systemd-Timers-Archiving-and-Tuning/student-lesson.md) · [Slides](./01-Cron-Systemd-Timers-Archiving-and-Tuning/slides/slides.md) |
| `6.2` | [Logs (`rsyslog`/`journald`), NTP (`chronyd`), Storage/NFS & Boot Repair](./02-Syslog-Journald-NTP-Storage-and-Boot-Recovery/readme.md) | RHCSA RH124 U13 · RH134 U3, U7–10 | [Plan](./02-Syslog-Journald-NTP-Storage-and-Boot-Recovery/lesson-plan.md) · [Worksheet](./02-Syslog-Journald-NTP-Storage-and-Boot-Recovery/student-lesson.md) · [Slides](./02-Syslog-Journald-NTP-Storage-and-Boot-Recovery/slides/slides.md) |
| `6.3` | [SELinux MAC, `firewalld`, Kickstart Automation & Rootless Containers](./03-SELinux-Firewalld-Kickstart-and-Containers/readme.md) | RHCSA RH134 U6, U11–13 | [Plan](./03-SELinux-Firewalld-Kickstart-and-Containers/lesson-plan.md) · [Worksheet](./03-SELinux-Firewalld-Kickstart-and-Containers/student-lesson.md) · [Slides](./03-SELinux-Firewalld-Kickstart-and-Containers/slides/slides.md) |
| `6.4` | [Unit 06 Review, Vocabulary Terms, Bug Hunt & RHCSA Check](./04-Review-Terms-Bug-Hunt-and-Standards-Check/readme.md) | RHCSA EX200 Review | [Plan](./04-Review-Terms-Bug-Hunt-and-Standards-Check/lesson-plan.md) · [Worksheet](./04-Review-Terms-Bug-Hunt-and-Standards-Check/student-lesson.md) · [Slides](./04-Review-Terms-Bug-Hunt-and-Standards-Check/slides/slides.md) |
| `6.5` | [Applied Cases (case1–case4) & RHCSA Remediation Demo Day](./05-Studio-Projects-Cases-and-Demo-Day/readme.md) | RHCSA EX200 Capstone | [Plan](./05-Studio-Projects-Cases-and-Demo-Day/lesson-plan.md) · [Worksheet](./05-Studio-Projects-Cases-and-Demo-Day/student-lesson.md) · [Slides](./05-Studio-Projects-Cases-and-Demo-Day/slides/slides.md) |

---

## 3. Core Engineering Lessons (`.1`–`.3`) Deep Dive

### Lesson 6.1 — Scheduling (`at`, `cron`, `systemd.timer`), `tar`/`rsync` & `tuned`/`nice`

**Standards:** `RHCSA RH134 U2, U4–5`  
**Summary:** Schedule 5-field cron jobs and systemd timers, archive/sync files securely (`tar`/`scp`/`rsync`), and tune workloads via `tuned-adm`.

When engineers skip foundational mental models in `Scheduling (`at`, `cron`, `systemd.timer`), `tar`/`rsync` & `tuned`/`nice``, outages and breaches trace directly back to unverified assumptions. Always begin by classifying boundaries cleanly: identify inputs, trust zones, privilege requirements, and deterministic failure modes before running production changes.

#### Worked Mental-Model Check (6.1)
1. State the exact invariant or specification governing `Scheduling (`at`, `cron`, `systemd.timer`), `tar`/`rsync` & `tuned`/`nice``.
2. Verify edge inputs by hand before writing scripts or commands.
3. Log outputs with explicit verification criteria so configuration drift is caught automatically.

### Lesson 6.2 — Logs (`rsyslog`/`journald`), NTP (`chronyd`), Storage/NFS & Boot Repair

**Standards:** `RHCSA RH124 U13 · RH134 U3, U7–10`  
**Summary:** Configure persistent journald + chrony NTP sync, partition/swap/Stratis/VDO/NFS mounts, and recover failed boots/fstab/root passwords.

Building resilient systems means designing defensively at the boundary. In Lesson `6.2`, you analyze how real implementations isolate faults, enforce least privilege, and validate inputs deterministically across filesystems, network packets, or access policies.

#### Line-by-Line Demo Inspection (`6.2`)

```python
print("[Unit 06 Worked Demo] SELinux & Firewall Alignment")
mode, ctx, ports = "Enforcing", "httpd_sys_content_t", ["443/tcp"]
print(f"SELinux={mode}, context={ctx}, open_ports={ports}")
```

And the companion strict Bash safeguard pattern:

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 06 Bash Demo] SELinux + Journald Check"
printf "SELinux=Enforcing Storage=persistent\n" | grep -q "Enforcing" && echo "MAC Enforcement Ready"
```

### Lesson 6.3 — SELinux MAC, `firewalld`, Kickstart Automation & Rootless Containers

**Standards:** `RHCSA RH134 U6, U11–13`  
**Summary:** Manage SELinux modes/contexts/booleans/port labels, enforce `firewalld` zones, automate installs with Kickstart, and deploy rootless Podman containers.

Every security control must be **observable and testable**. A rule or configuration that exists only in documentation fails under real load; automating checks cleanly in Python `unittest` and POSIX `bash` scripts guarantees repeatable baseline verification across laptops, VMs, and CI/CD pipelines.

### Security Architecture & Verification Matrix (`Confidentiality · Integrity · Availability`)

| Pillar | What Unit 06 Protects | How We Verify Automatically |
|---|---|---|
| **Confidentiality** | Least-privilege boundaries, restricted data access, encrypted transport/storage | Policy assertion tests + negative unauthorized-access test cases |
| **Integrity** | Deterministic syntax, checksum/hash checks, strict error-handling flags | `set -euo pipefail`, `bash -n`, immutable digest/order assertions |
| **Availability** | Fail-closed input validation, redundancy failover, clean cleanup on exit | Edge boundary inputs + `trap` sandbox isolation + recovery SLAs |

### Step-by-Step Line-by-Line Code & Lab Strategy

1. **Inspect inputs and types first:** Never trust unvalidated filenames, IPs, ports, or config lines; reject missing keys or out-of-range fields cleanly with `ValueError` or non-zero Bash status.
2. **Enforce fail-closed defaults:** When an access check, trunk audit, firewall ACL, or RoE authorization gate lacks an explicit match, deny/fail safely instead of falling open.
3. **Quote and canonicalize:** In Bash scripts, double-quote `"$var"`, capture command outputs cleanly before comparing, and isolate tests inside `mktemp -d` with cleanup `trap` handlers.
4. **Verify Red -> Green:** Confirm `0-student_files/unit-06/test_lab.py` and `test_bash_lab.sh` FAIL before coding, then engineer minimal pure-stdlib fixes until 100% GREEN.

---

## 4. Lesson 06.4 Review: Canonical Vocabulary & Concepts Glossary

Study every core term below using active recall, printed flashcards, or `python3 tools/flashcard_drill.py --unit 06`:

| Term / Concept | Technical Definition & Operational Significance | Bloom's | Cert Tag | Topic |
|---|---|---|---|---|
| `SELinux Enforcing vs Permissive vs Disabled` | Enforcing blocks & logs AVC denials; Permissive logs denials without blocking (debugging only); Disabled turns MAC off. | L2 Understand | `RHCSA` | SELinux |
| ``restorecon -Rv /var/www/html`` | Relabels files recursively to match official SELinux policy contexts (fixes `mv` context carryover!). | L3 Apply | `RHCSA` | SELinux |
| `Why `mv` Breaks SELinux While `cp` Works` | `mv` preserves source label (e.g. `user_home_t`); `cp` inherits destination parent folder's default label (`httpd_sys_content_t`). | L4 Analyze | `RHCSA` | SELinux |
| ``setsebool -P httpd_can_network_connect on`` | Toggles runtime SELinux boolean persistently (`-P`) without disabling Enforcing policy. | L3 Apply | `RHCSA` | SELinux |
| ``semanage port -a -t http_port_t -p tcp 8443`` | Permits `httpd_t` processes to bind custom TCP port 8443 under SELinux port labeling. | L3 Apply | `RHCSA` | SELinux |
| ``firewall-cmd --permanent --add-service=https`` | Writes rule to persistent firewalld zone config; requires `--reload` to take effect. | L3 Apply | `RHCSA` | Firewalld |
| `Persistent `journald` Path` | Creating `/var/log/journal` with `Storage=auto` preserves systemd logs across server reboots. | L1 Remember | `RHCSA` | Logging |
| ``chronyd` / `chronyc tracking`` | Maintains sub-millisecond NTP clock synchronization across servers for accurate log correlation. | L2 Understand | `RHCSA` | Time Sync |
| `5-Field `crontab` Order` | `minute (0-59)  hour (0-23)  day-of-month (1-31)  month (1-12)  day-of-week (0-7)`. | L1 Remember | `Shell-Bash` | Scheduling |
| ``at` vs `cron` vs `systemd.timer`` | `at` runs one future job once; `cron` repeats on minute schedule; `systemd.timer` ties cleanly into systemd logs/deps. | L2 Understand | `RHCSA` | Scheduling |
| ``tar -czf` vs `tar -xzf` vs `tar -tzf`` | `-c` create, `-x` extract, `-t` list contents, `-z` gzip (or `-j` bzip2, `-J` xz), `-f` archive filename. | L2 Understand | `Shell-Bash` | Compression |
| ``rsync -avz` Advantage` | Transfers only changed delta blocks incrementally over SSH while preserving attributes. | L2 Understand | `Shell-Bash` | File Transfer |
| ``/etc/fstab` UUID Safety` | Mounting by UUID survives disk controller/device name shifts (`/dev/sda` vs `/dev/sdb`) cleanly. | L2 Understand | `RHCSA` | Storage |
| ``mount -a` Validation Before Reboot` | Tests `/etc/fstab` immediately; catches typos before they drop the server into emergency boot mode. | L3 Apply | `RHCSA` | Storage |
| ``autofs` Automounter Benefit` | Mounts NFS exports on demand and unmounts idle shares automatically, preventing stale hang on boot. | L2 Understand | `RHCSA` | Storage |
| `Stratis vs VDO` | Stratis manages layered thin-provisioned pools/filesystems; VDO compresses and deduplicates block storage. | L2 Understand | `RHCSA` | Storage |
| ``tuned-adm active`` | Displays and applies kernel/CPU/I/O performance tuning profiles (`throughput-performance`, `virtual-guest`). | L1 Remember | `RHCSA` | Performance |
| ``rd.break` Boot Target Recovery` | Interrupts GRUB initramfs to mount `/sysroot` read-write, reset lost root password, and `touch /.autorelabel`. | L3 Apply | `RHCSA` | Boot Process |
| ``touch /.autorelabel` Importance` | Forces SELinux relabeling of `/etc/shadow` after resetting root password in `rd.break` rescue mode. | L4 Analyze | `RHCSA` | Boot Process |
| `Kickstart (`ks.cfg`) Automation` | Unattended declarative file automating RHEL partitions, packages, users, and post-install hardening. | L1 Remember | `RHCSA` | Provisioning |
| `Rootless Containers (`podman`)` | Runs OCI containers under unprivileged user namespaces without requiring a root daemon. | L2 Understand | `RHCSA` | Containers |
| `Container Bind Mount `:Z` Option` | Automatically relabels host bind-mount directories with private SELinux container context (`container_file_t`). | L3 Apply | `RHCSA` | Containers |
| ``journalctl -u sshd -p err..alert`` | Queries structured systemd logs filtered by service unit and severity priority. | L3 Apply | `RHCSA` | Logging |
| `Swap Space Role` | Dedicated partition/file backing anonymous inactive memory pages when physical RAM fills. | L1 Remember | `RHCSA` | Storage |

---

## 5. Tiered Bug Hunt: What Fails in Real Operations

> **Clown Makeup Meme — SELinux Edition**  
> - *Naive / Broken Habit:* Running `setenforce 0` permanently in production because SELinux blocked a mislabeled file.  
> - *Cyber-First Engineering Standard:* Checking `audit.log` AVC denials, fixing labels with `restorecon -Rv /var/www/html` or `semanage fcontext`, and keeping `Enforcing` ON.

### Tier 1 — Disabling SELinux Permanently (`setenforce 0`)

```text
echo 'SELINUX=disabled' > /etc/selinux/config
```

> **Root Cause & Fix:** Disabling SELinux strips Mandatory Access Control across the whole kernel; fix labels (`restorecon`) or booleans (`setsebool -P`) while staying `Enforcing`.

### Tier 2 — Forgetting `--permanent` in `firewall-cmd`

```text
firewall-cmd --zone=public --add-service=https  # works now, vanishes after reboot!
```

> **Root Cause & Fix:** Runtime rules disappear on reboot unless you add `--permanent` and run `firewall-cmd --reload`.

### Tier 3 — Unsynchronized Clocks & Volatile Journald Breaking Forensics

```text
chronyd stopped + no /var/log/journal directory
```

> **Root Cause & Fix:** Reboots erase volatile `/run/log/journal` logs and skewed clocks scramble SIEM incident timelines across servers.

---

## 6. Paper-First Computation & Verification Bridge

Before touching your keyboard for automated grading, complete [handwritten-worksheet.md](./handwritten/handwritten-worksheet.md) cleanly on paper, then prove your paper work in Python via [handwritten_check.py](../0-student_files/unit-06/handwritten_check.py) and `python3 tools/check_handwritten.py --unit 06`.

- **Question 1 Drill:** Write the command that restores default SELinux contexts recursively on `/var/www/html`: `____________________`.
- **Question 2 Drill:** Which directory must exist (with `Storage=auto`) to make `systemd-journald` logs survive across reboots? (`________________`)
- **Question 3 Drill:** Write a 5-field `crontab` expression running at `02:15` every Monday through Friday (`______________`).

---

## 7. Hands-On TDD Lab, Bash Automation & Applied Cases (`.5`)

Run the Red -> Green workflow inside our offline-safe workspace (`0-student_files/unit-06/`):

```bash
python3 06-Linux-Automation-Logs-SELinux-and-Containers/03-SELinux-Firewalld-Kickstart-and-Containers/code/lesson_demo.py
bash 06-Linux-Automation-Logs-SELinux-and-Containers/01-Cron-Systemd-Timers-Archiving-and-Tuning/code/lesson_demo.sh
python3 -m unittest 0-student_files/unit-06/test_lab.py -v && bash 0-student_files/unit-06/test_bash_lab.sh
```

### Applied Studio Cases (`case1`–`case4` for Lesson `.5`)

- **`case1` — SELinux & Firewalld Web Lockdown:** Verify `Enforcing` posture, `httpd_sys_content_t` contexts, and strict `443/tcp` firewalld allowlists.
- **`case2` — Journald NTP Skew & Brute-Force Detector:** Flag backward clock timestamps and SSH auth-fail bursts across journal streams.
- **`case3` — Automated Tar + Rsync Backup Pipeline:** Validate 5-field cron schedules and build verified `.tar.gz` archives cleanly.
- **`case4` — Rootless Container & Boot Rescue Playbook:** Document `rd.break` root recovery, `/etc/fstab` UUID rescue, and Podman systemd units.

---

## 8. Safety, Ethics & Assessment Checkpoints

All labs follow [Lab Safety & Ethics Charter](../0-documentation/lab-safety-and-ethics-charter.md) inside isolated offline sandboxes with zero external network probes. Confirm mastery via [Quiz 1](./quizzes/quiz-1-concepts.md), [Quiz 2](./quizzes/quiz-2-application.md), the [50-Question Summative Exam](./quizzes/unit-test-50.md), and the [Book Chapter](../books/manuscripts/vol-02/ch-06-unit-06.md).
