# Unit 02 Master Flashcard Deck (24 Cards) — Operating Systems, Virtualization & Endpoint Hardening

> Practice offline interactively: `python3 tools/flashcard_drill.py --unit 02` · Anki import: [unit-flashcards.csv](./unit-flashcards.csv)

| # | Front (Prompt / Command) | Back (Exact Technical Answer) | Bloom's | Cert / Standard | Topic |
|---|---|---|---|---|---|
| 1 | Type-1 vs Type-2 Hypervisor | Type-1 (bare-metal: ESXi, Proxmox, Hyper-V) runs directly on hardware; Type-2 (VirtualBox) runs atop HostOS. | L2 Understand | `CompTIA-A+` | Virtualization |
| 2 | HostOS vs GuestOS | HostOS controls physical hardware; GuestOS runs inside virtualized hardware provided by the hypervisor. | L1 Remember | `CompTIA-A+` | Virtualization |
| 3 | 3-2-1 Backup Strategy | 3 total copies, on 2 different media types, with at least 1 copy stored offsite/offline. | L1 Remember | `CompTIA-A+` | Backups |
| 4 | BitLocker + TPM vs LUKS | Full-disk encryption protecting Data at Rest; TPM binds BitLocker keys to motherboard integrity. | L2 Understand | `CompTIA-Sec+` | Disk Encryption |
| 5 | MIT vs GPL-3.0 License | MIT permits closed-source derivatives; GPL-3.0 copyleft requires disclosing source of distributed derivatives. | L2 Understand | `CompTIA-ITF+` | Licensing |
| 6 | Parameterized SQL Query (?) | Separates SQL syntax from data values, neutralizing SQL injection attacks. | L3 Apply | `CompTIA-ITF+` | Databases |
| 7 | Relational DB Primary vs Foreign Key | Primary key uniquely identifies a row; foreign key enforces referential link to another table. | L1 Remember | `CompTIA-ITF+` | Databases |
| 8 | 7-Step Malware Removal Step 1 | Investigate and verify malware symptoms before disabling anything blindly. | L1 Remember | `CompTIA-A+` | Malware Removal |
| 9 | 7-Step Malware Removal Quarantine | Isolate infected host from network/Wi-Fi and disable System Restore before remediation. | L2 Understand | `CompTIA-A+` | Malware Removal |
| 10 | MDM (Mobile Device Management) | Enforces PINs, remote wipe, disk encryption, and app allowlists across corporate iOS/Android fleets. | L1 Remember | `CompTIA-A+` | Mobile Security |
| 11 | Least Privilege Standard Account | Daily users run without admin rights, prompting UAC/sudo only for explicit administrative tasks. | L2 Understand | `CompTIA-Sec+` | Access Control |
| 12 | Windows Registry vs Linux /etc | Windows stores system/app config in hierarchical Registry hives; Linux uses plain-text files in /etc. | L2 Understand | `CompTIA-A+` | OS Internals |
| 13 | VM Snapshot vs Full Backup | Snapshots capture delta disk state for quick rollback; they are NOT independent backups against hardware loss. | L2 Understand | `CompTIA-A+` | Virtualization |
| 14 | macOS Gatekeeper & FileVault | Gatekeeper checks signed app notarization; FileVault encrypts APFS volumes at rest. | L1 Remember | `CompTIA-A+` | macOS |
| 15 | Embedded / RTOS OS | Deterministic, minimal-footprint OS powering routers, industrial controllers, and medical gear. | L1 Remember | `CompTIA-ITF+` | OS Types |
| 16 | Software Compatibility Mode | Allows legacy apps to run under emulated older OS API versions or sandboxed containers. | L1 Remember | `CompTIA-ITF+` | Applications |
| 17 | SQL vs NoSQL Use Case | Relational SQL enforces rigid ACID tables; NoSQL stores flexible JSON documents/key-values at scale. | L2 Understand | `CompTIA-ITF+` | Databases |
| 18 | SaaS vs PaaS vs IaaS | SaaS=managed app (Office 365); PaaS=managed runtime; IaaS=rented VMs/networks. | L2 Understand | `CompTIA-A+` | Cloud Models |
| 19 | Windows BitLocker Recovery Key | 48-digit key escrowed in AD/Entra/offline vault to unlock encrypted drives if TPM state changes. | L1 Remember | `CompTIA-A+` | Windows Security |
| 20 | End-of-Life (EOL) OS Risk | Vendor ceases security patches, leaving newly discovered CVEs permanently exploitable. | L2 Understand | `CompTIA-Sec+` | Patch Mgmt |
| 21 | Safe Mode Diagnostic Boot | Loads minimal drivers and disables startup items to isolate crashes or remove persistent malware. | L2 Understand | `CompTIA-A+` | Troubleshooting |
| 22 | Virtual Memory / Pagefile / Swap | Disk-backed overflow extending physical RAM; excessive swapping degrades performance severely. | L2 Understand | `CompTIA-A+` | OS Internals |
| 23 | App Store / Repo Code Signing | Cryptographic publisher signatures preventing tampered binaries from executing silently. | L2 Understand | `CompTIA-Sec+` | App Security |
| 24 | /etc/os-release File | Standard Linux text file containing ID, VERSION_ID, and PRETTY_NAME for automated detection. | L1 Remember | `RHCSA` | Linux Basics |
