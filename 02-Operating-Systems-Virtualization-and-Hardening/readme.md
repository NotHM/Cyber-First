# Unit 02 — Operating Systems, Virtualization & Endpoint Hardening

> **Course:** ITS/CIS 101 · Year 1 Semester 1 · **Volume 1: Computing Hardware, Operating Systems & Shell/Bash Foundations**  
> **Pacing:** 55 Hours (22 Classroom / 33 Lab)  
> **Certification & Roadmap Mapping:** ITF+ U1–U2, U5 · A+ 220-1101/1102 (U4, U6–9, U12, U14–15) · Roadmap-Cyber OS & Virtualization

[Back to Curriculum Roadmap](../README.md) · [Unit Guide](./unit-guide.md) · [Setup Guide](./setup-guide.md) · [Paper Worksheet](./handwritten/handwritten-worksheet.md) · [Flashcards](./flashcards/unit-flashcards.md) · [Audiobook Script](./audiobook/unit-02-audiobook-script.md) · [50-Q Exam](./quizzes/unit-test-50.md) · [Student Starter Labs](../0-student_files/unit-02/STUDENT_WALKTHROUGH.md)

---

## 1. Opening Case Study: The Overcommitted Hypervisor & The Unpatched Kiosk

An IT team spins up four lab VMs totaling 32 GB RAM on a 32 GB host, starving HostOS until everything freezes. Meanwhile, a public kiosk runs an unpatched OS under an Administrator account without disk encryption. Today you engineer hypervisor budgets, OS isolation, SQLite asset audits, and endpoint hardening.

Why does this matter? Because in production cybersecurity and enterprise IT, misconfigurations do not announce themselves politely. Every unit in **Cyber-First** teaches you the mental model FIRST, proves it on paper SECOND, automates verification in **Bash + Python 3** THIRD, and pressure-tests your judgment under Bloom's Level 4–5 incident scenarios!

```text
+-------------------------------------------------------------------------+
|               CYBER-FIRST UNIT 02 ENGINEERING WORKFLOW                 |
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
| `2.1` | [Workstation, Server, Mobile & Embedded OS Architecture](./01-Windows-Linux-macOS-and-Mobile-OS-Basics/readme.md) | ITF+ U1 · A+ U4, U7, U12 | [Plan](./01-Windows-Linux-macOS-and-Mobile-OS-Basics/lesson-plan.md) · [Worksheet](./01-Windows-Linux-macOS-and-Mobile-OS-Basics/student-lesson.md) · [Slides](./01-Windows-Linux-macOS-and-Mobile-OS-Basics/slides/slides.md) |
| `2.2` | [Type-1 & Type-2 Virtualization, Resource Sizing & Cloud Intro](./02-Virtualization-Hypervisors-and-Cloud-Models/readme.md) | A+ U6 · Roadmap Virtualization | [Plan](./02-Virtualization-Hypervisors-and-Cloud-Models/lesson-plan.md) · [Worksheet](./02-Virtualization-Hypervisors-and-Cloud-Models/student-lesson.md) · [Slides](./02-Virtualization-Hypervisors-and-Cloud-Models/slides/slides.md) |
| `2.3` | [Endpoint Hardening, Licensing, Parameterized SQL & 3-2-1 Backups](./03-Endpoint-Hardening-Licensing-DBs-and-Backups/readme.md) | ITF+ U2, U5 · A+ U8–9, U14 | [Plan](./03-Endpoint-Hardening-Licensing-DBs-and-Backups/lesson-plan.md) · [Worksheet](./03-Endpoint-Hardening-Licensing-DBs-and-Backups/student-lesson.md) · [Slides](./03-Endpoint-Hardening-Licensing-DBs-and-Backups/slides/slides.md) |
| `2.4` | [Unit 02 Review, Vocabulary Terms, Bug Hunt & Troubleshooting](./04-Review-Terms-Bug-Hunt-and-Standards-Check/readme.md) | A+ 7-Step Methodology | [Plan](./04-Review-Terms-Bug-Hunt-and-Standards-Check/lesson-plan.md) · [Worksheet](./04-Review-Terms-Bug-Hunt-and-Standards-Check/student-lesson.md) · [Slides](./04-Review-Terms-Bug-Hunt-and-Standards-Check/slides/slides.md) |
| `2.5` | [Applied Cases (case1–case4) & Semester 1 PC/OS Capstone](./05-Studio-Projects-Cases-and-Demo-Day/readme.md) | A+ U15 Build Capstone | [Plan](./05-Studio-Projects-Cases-and-Demo-Day/lesson-plan.md) · [Worksheet](./05-Studio-Projects-Cases-and-Demo-Day/student-lesson.md) · [Slides](./05-Studio-Projects-Cases-and-Demo-Day/slides/slides.md) |

---

## 3. Core Engineering Lessons (`.1`–`.3`) Deep Dive

### Lesson 2.1 — Workstation, Server, Mobile & Embedded OS Architecture

**Standards:** `ITF+ U1 · A+ U4, U7, U12`  
**Summary:** Compare Windows, Linux, macOS, iOS, Android, and RTOS; navigate GUI and CLI management tools.

When engineers skip foundational mental models in `Workstation, Server, Mobile & Embedded OS Architecture`, outages and breaches trace directly back to unverified assumptions. Always begin by classifying boundaries cleanly: identify inputs, trust zones, privilege requirements, and deterministic failure modes before running production changes.

#### Worked Mental-Model Check (2.1)
1. State the exact invariant or specification governing `Workstation, Server, Mobile & Embedded OS Architecture`.
2. Verify edge inputs by hand before writing scripts or commands.
3. Log outputs with explicit verification criteria so configuration drift is caught automatically.

### Lesson 2.2 — Type-1 & Type-2 Virtualization, Resource Sizing & Cloud Intro

**Standards:** `A+ U6 · Roadmap Virtualization`  
**Summary:** Differentiate Type-1 (ESXi/Proxmox) vs Type-2 (VirtualBox/VMware Workstation), HostOS vs GuestOS, and cloud IaaS/PaaS/SaaS.

Building resilient systems means designing defensively at the boundary. In Lesson `2.2`, you analyze how real implementations isolate faults, enforce least privilege, and validate inputs deterministically across filesystems, network packets, or access policies.

#### Line-by-Line Demo Inspection (`2.2`)

```python
print("[Unit 02 Worked Demo] Hypervisor & Endpoint Posture")
ram_gb, vms = 32, [8, 8]
headroom = ram_gb - sum(vms)
print(f"Host RAM={ram_gb}GB, VMs={vms}, Remaining Host Headroom={headroom}GB (OK={headroom >= 4})")
```

And the companion strict Bash safeguard pattern:

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 02 Bash Demo] Endpoint & OS Security Check"
printf "DiskCrypto=ENABLED Firewall=ON PatchDays=3 -> COMPLIANT\n"
```

### Lesson 2.3 — Endpoint Hardening, Licensing, Parameterized SQL & 3-2-1 Backups

**Standards:** `ITF+ U2, U5 · A+ U8–9, U14`  
**Summary:** Configure BitLocker/LUKS, least privilege, malware removal methodology, MIT vs GPL licensing, and SQLite asset audits.

Every security control must be **observable and testable**. A rule or configuration that exists only in documentation fails under real load; automating checks cleanly in Python `unittest` and POSIX `bash` scripts guarantees repeatable baseline verification across laptops, VMs, and CI/CD pipelines.

### Security Architecture & Verification Matrix (`Confidentiality · Integrity · Availability`)

| Pillar | What Unit 02 Protects | How We Verify Automatically |
|---|---|---|
| **Confidentiality** | Least-privilege boundaries, restricted data access, encrypted transport/storage | Policy assertion tests + negative unauthorized-access test cases |
| **Integrity** | Deterministic syntax, checksum/hash checks, strict error-handling flags | `set -euo pipefail`, `bash -n`, immutable digest/order assertions |
| **Availability** | Fail-closed input validation, redundancy failover, clean cleanup on exit | Edge boundary inputs + `trap` sandbox isolation + recovery SLAs |

### Step-by-Step Line-by-Line Code & Lab Strategy

1. **Inspect inputs and types first:** Never trust unvalidated filenames, IPs, ports, or config lines; reject missing keys or out-of-range fields cleanly with `ValueError` or non-zero Bash status.
2. **Enforce fail-closed defaults:** When an access check, trunk audit, firewall ACL, or RoE authorization gate lacks an explicit match, deny/fail safely instead of falling open.
3. **Quote and canonicalize:** In Bash scripts, double-quote `"$var"`, capture command outputs cleanly before comparing, and isolate tests inside `mktemp -d` with cleanup `trap` handlers.
4. **Verify Red -> Green:** Confirm `0-student_files/unit-02/test_lab.py` and `test_bash_lab.sh` FAIL before coding, then engineer minimal pure-stdlib fixes until 100% GREEN.

---

## 4. Lesson 02.4 Review: Canonical Vocabulary & Concepts Glossary

Study every core term below using active recall, printed flashcards, or `python3 tools/flashcard_drill.py --unit 02`:

| Term / Concept | Technical Definition & Operational Significance | Bloom's | Cert Tag | Topic |
|---|---|---|---|---|
| `Type-1 vs Type-2 Hypervisor` | Type-1 (bare-metal: ESXi, Proxmox, Hyper-V) runs directly on hardware; Type-2 (VirtualBox) runs atop HostOS. | L2 Understand | `CompTIA-A+` | Virtualization |
| `HostOS vs GuestOS` | HostOS controls physical hardware; GuestOS runs inside virtualized hardware provided by the hypervisor. | L1 Remember | `CompTIA-A+` | Virtualization |
| `3-2-1 Backup Strategy` | 3 total copies, on 2 different media types, with at least 1 copy stored offsite/offline. | L1 Remember | `CompTIA-A+` | Backups |
| `BitLocker + TPM vs LUKS` | Full-disk encryption protecting Data at Rest; TPM binds BitLocker keys to motherboard integrity. | L2 Understand | `CompTIA-Sec+` | Disk Encryption |
| `MIT vs GPL-3.0 License` | MIT permits closed-source derivatives; GPL-3.0 copyleft requires disclosing source of distributed derivatives. | L2 Understand | `CompTIA-ITF+` | Licensing |
| `Parameterized SQL Query (?)` | Separates SQL syntax from data values, neutralizing SQL injection attacks. | L3 Apply | `CompTIA-ITF+` | Databases |
| `Relational DB Primary vs Foreign Key` | Primary key uniquely identifies a row; foreign key enforces referential link to another table. | L1 Remember | `CompTIA-ITF+` | Databases |
| `7-Step Malware Removal Step 1` | Investigate and verify malware symptoms before disabling anything blindly. | L1 Remember | `CompTIA-A+` | Malware Removal |
| `7-Step Malware Removal Quarantine` | Isolate infected host from network/Wi-Fi and disable System Restore before remediation. | L2 Understand | `CompTIA-A+` | Malware Removal |
| `MDM (Mobile Device Management)` | Enforces PINs, remote wipe, disk encryption, and app allowlists across corporate iOS/Android fleets. | L1 Remember | `CompTIA-A+` | Mobile Security |
| `Least Privilege Standard Account` | Daily users run without admin rights, prompting UAC/sudo only for explicit administrative tasks. | L2 Understand | `CompTIA-Sec+` | Access Control |
| `Windows Registry vs Linux /etc` | Windows stores system/app config in hierarchical Registry hives; Linux uses plain-text files in /etc. | L2 Understand | `CompTIA-A+` | OS Internals |
| `VM Snapshot vs Full Backup` | Snapshots capture delta disk state for quick rollback; they are NOT independent backups against hardware loss. | L2 Understand | `CompTIA-A+` | Virtualization |
| `macOS Gatekeeper & FileVault` | Gatekeeper checks signed app notarization; FileVault encrypts APFS volumes at rest. | L1 Remember | `CompTIA-A+` | macOS |
| `Embedded / RTOS OS` | Deterministic, minimal-footprint OS powering routers, industrial controllers, and medical gear. | L1 Remember | `CompTIA-ITF+` | OS Types |
| `Software Compatibility Mode` | Allows legacy apps to run under emulated older OS API versions or sandboxed containers. | L1 Remember | `CompTIA-ITF+` | Applications |
| `SQL vs NoSQL Use Case` | Relational SQL enforces rigid ACID tables; NoSQL stores flexible JSON documents/key-values at scale. | L2 Understand | `CompTIA-ITF+` | Databases |
| `SaaS vs PaaS vs IaaS` | SaaS=managed app (Office 365); PaaS=managed runtime; IaaS=rented VMs/networks. | L2 Understand | `CompTIA-A+` | Cloud Models |
| `Windows BitLocker Recovery Key` | 48-digit key escrowed in AD/Entra/offline vault to unlock encrypted drives if TPM state changes. | L1 Remember | `CompTIA-A+` | Windows Security |
| `End-of-Life (EOL) OS Risk` | Vendor ceases security patches, leaving newly discovered CVEs permanently exploitable. | L2 Understand | `CompTIA-Sec+` | Patch Mgmt |
| `Safe Mode Diagnostic Boot` | Loads minimal drivers and disables startup items to isolate crashes or remove persistent malware. | L2 Understand | `CompTIA-A+` | Troubleshooting |
| `Virtual Memory / Pagefile / Swap` | Disk-backed overflow extending physical RAM; excessive swapping degrades performance severely. | L2 Understand | `CompTIA-A+` | OS Internals |
| `App Store / Repo Code Signing` | Cryptographic publisher signatures preventing tampered binaries from executing silently. | L2 Understand | `CompTIA-Sec+` | App Security |
| `/etc/os-release File` | Standard Linux text file containing ID, VERSION_ID, and PRETTY_NAME for automated detection. | L1 Remember | `RHCSA` | Linux Basics |

---

## 5. Tiered Bug Hunt: What Fails in Real Operations

> **Two Buttons Meme — Hypervisor Edition**  
> - *Naive / Broken Habit:* Giving 100% of host RAM to Guest VMs and wondering why HostOS swaps to death.  
> - *Cyber-First Engineering Standard:* Always reserving >= 4 GB for HostOS/hypervisor overhead and verifying 3-2-1 backups before snapshots.

### Tier 1 — HostOS Memory Starvation

```text
fits = sum(vm_ram) <= host_ram_gb
```

> **Root Cause & Fix:** Reserving zero memory for HostOS/hypervisor causes severe swap thrashing and VM crashes; reserve at least 4 GB.

### Tier 2 — SQL Injection Inside Asset Query

```text
cur.execute(f'SELECT hostname FROM hosts WHERE patch_level < {level}')
```

> **Root Cause & Fix:** String formatting mixes user input into SQL grammar; always bind parameters via cur.execute('... WHERE patch_level < ?', (level,)).

### Tier 3 — Treating Snapshots as Backups

```text
Delete offline backups because 'VMware snapshots exist on the same SAN'
```

> **Root Cause & Fix:** Snapshots depend on parent disks on the same storage pool; if the SAN fails or ransomware hits, snapshots vanish too. Enforce 3-2-1.

---

## 6. Paper-First Computation & Verification Bridge

Before touching your keyboard for automated grading, complete [handwritten-worksheet.md](./handwritten/handwritten-worksheet.md) cleanly on paper, then prove your paper work in Python via [handwritten_check.py](../0-student_files/unit-02/handwritten_check.py) and `python3 tools/check_handwritten.py --unit 02`.

- **Question 1 Drill:** A Type-1 ESXi host has `64 GB` RAM and reserves `4 GB` for hypervisor overhead. Compute usable guest RAM (`____ GB`) and how many `8 GB` VMs fit cleanly.
- **Question 2 Drill:** State the **3-2-1 Backup Rule** numbers (`copies`, `distinct media`, `offsite copies`).
- **Question 3 Drill:** Can proprietary closed-source software legally bundle a `GPL-3.0` library without disclosing source code? Circle `True` or `False` and explain why.

---

## 7. Hands-On TDD Lab, Bash Automation & Applied Cases (`.5`)

Run the Red -> Green workflow inside our offline-safe workspace (`0-student_files/unit-02/`):

```bash
python3 02-Operating-Systems-Virtualization-and-Hardening/01-Windows-Linux-macOS-and-Mobile-OS-Basics/code/lesson_demo.py
bash -n 02-Operating-Systems-Virtualization-and-Hardening/01-Windows-Linux-macOS-and-Mobile-OS-Basics/code/lesson_demo.sh
python3 -m unittest 0-student_files/unit-02/test_lab.py -v
```

### Applied Studio Cases (`case1`–`case4` for Lesson `.5`)

- **`case1` — Cyber Range Hypervisor Planner:** Size multi-VM lab pods (Kali, RHEL, SIEM) without starving HostOS RAM or vCPU limits.
- **`case2` — SQLite Fleet Patch Auditor:** Store host patch tables in SQLite and execute parameterized SQL queries for overdue systems.
- **`case3` — OSS License & Compliance Screener:** Verify MIT, Apache-2.0, GPL-3.0, and Proprietary distribution compatibility before shipping tools.
- **`case4` — 3-2-1 Backup & Malware Triage CLI:** Automate os-release detection and 3-2-1 backup policy verification in Bash.

---

## 8. Safety, Ethics & Assessment Checkpoints

All labs follow [Lab Safety & Ethics Charter](../0-documentation/lab-safety-and-ethics-charter.md) inside isolated offline sandboxes with zero external network probes. Confirm mastery via [Quiz 1](./quizzes/quiz-1-concepts.md), [Quiz 2](./quizzes/quiz-2-application.md), the [50-Question Summative Exam](./quizzes/unit-test-50.md), and the [Book Chapter](../books/manuscripts/vol-01/ch-02-unit-02.md).
