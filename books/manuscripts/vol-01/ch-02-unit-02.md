# Chapter 2: Operating Systems, Virtualization & Endpoint Hardening

> **Course:** ITS/CIS 101 · Year 1 Semester 1 · **Pacing:** 55 Hours (22 Classroom / 33 Lab)  
> **Standards:** ITF+ U1–U2, U5 · A+ 220-1101/1102 (U4, U6–9, U12, U14–15) · Roadmap-Cyber OS & Virtualization

## Opening Case & Architecture

An IT team spins up four lab VMs totaling 32 GB RAM on a 32 GB host, starving HostOS until everything freezes. Meanwhile, a public kiosk runs an unpatched OS under an Administrator account without disk encryption. Today you engineer hypervisor budgets, OS isolation, SQLite asset audits, and endpoint hardening.

:::meme
**Two Buttons Meme — Hypervisor Edition**  
- *Broken Approach:* Giving 100% of host RAM to Guest VMs and wondering why HostOS swaps to death.  
- *Engineering Standard:* Always reserving >= 4 GB for HostOS/hypervisor overhead and verifying 3-2-1 backups before snapshots.
:::

## Lessons Overview

- **2.1 — Workstation, Server, Mobile & Embedded OS Architecture:** Compare Windows, Linux, macOS, iOS, Android, and RTOS; navigate GUI and CLI management tools.
- **2.2 — Type-1 & Type-2 Virtualization, Resource Sizing & Cloud Intro:** Differentiate Type-1 (ESXi/Proxmox) vs Type-2 (VirtualBox/VMware Workstation), HostOS vs GuestOS, and cloud IaaS/PaaS/SaaS.
- **2.3 — Endpoint Hardening, Licensing, Parameterized SQL & 3-2-1 Backups:** Configure BitLocker/LUKS, least privilege, malware removal methodology, MIT vs GPL licensing, and SQLite asset audits.

:::hand-and-proof
### Paper-First Computation & Trace Exercise
1. A Type-1 ESXi host has `64 GB` RAM and reserves `4 GB` for hypervisor overhead. Compute usable guest RAM (`____ GB`) and how many `8 GB` VMs fit cleanly.
2. State the **3-2-1 Backup Rule** numbers (`copies`, `distinct media`, `offsite copies`).
3. Can proprietary closed-source software legally bundle a `GPL-3.0` library without disclosing source code? Circle `True` or `False` and explain why.
4. **Trace/Refactor:** Given `R_host = R_reserve + N_vms * R_vm`, solve algebraically for `N_vms = ________________________` (integer floor).
5. **Proof/Rationale:** Write a 2-column rationale proving why SQLite queries MUST use parameterized `?` placeholders instead of Python f-string interpolation when auditing host patch levels.
:::

:::bug-hunt
### Tiered Debugging Challenges
1. **Tier 1 — HostOS Memory Starvation:** `fits = sum(vm_ram) <= host_ram_gb` — Reserving zero memory for HostOS/hypervisor causes severe swap thrashing and VM crashes; reserve at least 4 GB.
2. **Tier 2 — SQL Injection Inside Asset Query:** `cur.execute(f'SELECT hostname FROM hosts WHERE patch_level < {level}')` — String formatting mixes user input into SQL grammar; always bind parameters via cur.execute('... WHERE patch_level < ?', (level,)).
3. **Tier 3 — Treating Snapshots as Backups:** `Delete offline backups because 'VMware snapshots exist on the same SAN'` — Snapshots depend on parent disks on the same storage pool; if the SAN fails or ransomware hits, snapshots vanish too. Enforce 3-2-1.
:::

## Canonical Terminology Reference

| Term | Operational Meaning | Cert / Standard |
|---|---|---|
| `Type-1 vs Type-2 Hypervisor` | Type-1 (bare-metal: ESXi, Proxmox, Hyper-V) runs directly on hardware; Type-2 (VirtualBox) runs atop HostOS. | `CompTIA-A+` |
| `HostOS vs GuestOS` | HostOS controls physical hardware; GuestOS runs inside virtualized hardware provided by the hypervisor. | `CompTIA-A+` |
| `3-2-1 Backup Strategy` | 3 total copies, on 2 different media types, with at least 1 copy stored offsite/offline. | `CompTIA-A+` |
| `BitLocker + TPM vs LUKS` | Full-disk encryption protecting Data at Rest; TPM binds BitLocker keys to motherboard integrity. | `CompTIA-Sec+` |
| `MIT vs GPL-3.0 License` | MIT permits closed-source derivatives; GPL-3.0 copyleft requires disclosing source of distributed derivatives. | `CompTIA-ITF+` |
| `Parameterized SQL Query (?)` | Separates SQL syntax from data values, neutralizing SQL injection attacks. | `CompTIA-ITF+` |
| `Relational DB Primary vs Foreign Key` | Primary key uniquely identifies a row; foreign key enforces referential link to another table. | `CompTIA-ITF+` |
| `7-Step Malware Removal Step 1` | Investigate and verify malware symptoms before disabling anything blindly. | `CompTIA-A+` |
| `7-Step Malware Removal Quarantine` | Isolate infected host from network/Wi-Fi and disable System Restore before remediation. | `CompTIA-A+` |
| `MDM (Mobile Device Management)` | Enforces PINs, remote wipe, disk encryption, and app allowlists across corporate iOS/Android fleets. | `CompTIA-A+` |
| `Least Privilege Standard Account` | Daily users run without admin rights, prompting UAC/sudo only for explicit administrative tasks. | `CompTIA-Sec+` |
| `Windows Registry vs Linux /etc` | Windows stores system/app config in hierarchical Registry hives; Linux uses plain-text files in /etc. | `CompTIA-A+` |
| `VM Snapshot vs Full Backup` | Snapshots capture delta disk state for quick rollback; they are NOT independent backups against hardware loss. | `CompTIA-A+` |
| `macOS Gatekeeper & FileVault` | Gatekeeper checks signed app notarization; FileVault encrypts APFS volumes at rest. | `CompTIA-A+` |
| `Embedded / RTOS OS` | Deterministic, minimal-footprint OS powering routers, industrial controllers, and medical gear. | `CompTIA-ITF+` |
| `Software Compatibility Mode` | Allows legacy apps to run under emulated older OS API versions or sandboxed containers. | `CompTIA-ITF+` |
| `SQL vs NoSQL Use Case` | Relational SQL enforces rigid ACID tables; NoSQL stores flexible JSON documents/key-values at scale. | `CompTIA-ITF+` |
| `SaaS vs PaaS vs IaaS` | SaaS=managed app (Office 365); PaaS=managed runtime; IaaS=rented VMs/networks. | `CompTIA-A+` |
| `Windows BitLocker Recovery Key` | 48-digit key escrowed in AD/Entra/offline vault to unlock encrypted drives if TPM state changes. | `CompTIA-A+` |
| `End-of-Life (EOL) OS Risk` | Vendor ceases security patches, leaving newly discovered CVEs permanently exploitable. | `CompTIA-Sec+` |
| `Safe Mode Diagnostic Boot` | Loads minimal drivers and disables startup items to isolate crashes or remove persistent malware. | `CompTIA-A+` |
| `Virtual Memory / Pagefile / Swap` | Disk-backed overflow extending physical RAM; excessive swapping degrades performance severely. | `CompTIA-A+` |
| `App Store / Repo Code Signing` | Cryptographic publisher signatures preventing tampered binaries from executing silently. | `CompTIA-Sec+` |
| `/etc/os-release File` | Standard Linux text file containing ID, VERSION_ID, and PRETTY_NAME for automated detection. | `RHCSA` |

## Student Lab & Verification Checkpoint

Review full worked notes in [Unit 02 Chapter](../../../02-Operating-Systems-Virtualization-and-Hardening/readme.md), verify all code safely offline in [Student Walkthrough](../../../0-student_files/unit-02/STUDENT_WALKTHROUGH.md), and uphold the [Lab Safety & Ethics Charter](../../../0-documentation/lab-safety-and-ethics-charter.md).

:::metacognition
- Which invariant in Unit 02 can fail silently even when syntax checks look clean?
- How do your Python unit assertions and Bash `set -euo pipefail` guards prove correctness without manual guesswork?
:::

:::teacher
### Teacher's Edition Notes, Facilitation & Diagnostic Key
- **Pacing Note:** Spend minimum 30 minutes on paper worksheet drills (`A Type-1 ESXi host has `64 GB` RAM and reserves `4 GB` for hypervisor overhead. Compute usable guest RAM (`____ GB`) and how many `8 GB` VMs fit cleanly.`) before opening terminals.
- **Socratic Prompt:** Ask students why `Tier 1 — HostOS Memory Starvation` passes naive visual inspection yet fails automated verification.
- **Sample Mastery Exam Answers (Q1–Q5 Preview):**
- **Q1:** `C` (L1, `CompTIA-ITF+`) — The OS kernel manages CPU, RAM, and I/O.
- **Q2:** `B` (L1, `CompTIA-A+`) — Type-2 hypervisors run atop a host OS.
- **Q3:** `A` (L1, `CompTIA-A+`) — Terminal/PowerShell/CMD provide CLI OS control.
- **Q4:** `B` (L1, `CompTIA-ITF+`) — iOS powers Apple mobile devices.
- **Q5:** `D` (L1, `CompTIA-A+`) — 3-2-1 ensures resilient multi-location recovery.
- Full 50-question key: `02-Operating-Systems-Virtualization-and-Hardening/quizzes/unit-test-50-answer-key.md`.
:::
