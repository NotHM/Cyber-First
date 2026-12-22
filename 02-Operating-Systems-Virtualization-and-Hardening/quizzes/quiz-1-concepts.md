# Unit 02 Quiz 1 — Core Concepts & Mental Models (Bloom's L1–L2)

14 certification-aligned conceptual items covering Operating Systems, Virtualization & Endpoint Hardening.

---

**1.** `[L1 · CompTIA-A+]` Which hypervisor type installs directly onto bare-metal server hardware?

- **A.** Container shim
- **B.** BIOS wrapper
- **C.** Type-1
- **D.** Type-2

**2.** `[L1 · CompTIA-A+]` What does the '1' stand for in the 3-2-1 backup rule?

- **A.** 1 copy stored offsite/offline
- **B.** 1 hour RPO
- **C.** 1 RAID array
- **D.** 1 cloud provider only

**3.** `[L1 · CompTIA-A+]` Which macOS feature encrypts the entire startup disk at rest?

- **A.** Gatekeeper
- **B.** FileVault
- **C.** Time Machine
- **D.** Spotlight

**4.** `[L2 · CompTIA-ITF+]` Which open-source license allows commercial closed-source bundling without disclosing source?

- **A.** AGPL-3.0
- **B.** Copyleft
- **C.** MIT
- **D.** GPL-3.0

**5.** `[L2 · CompTIA-A+]` Why is a VM snapshot NOT a replacement for a 3-2-1 backup?

- **A.** Snapshots disable networking
- **B.** Snapshots delete CPU cores
- **C.** Snapshots encrypt RAM only
- **D.** Snapshots live on the same underlying storage

**6.** `[L2 · CompTIA-ITF+]` Which SQL practice stops untrusted input from altering query structure?

- **A.** String f-strings
- **B.** Base64 encoding SQL
- **C.** Parameterized ? placeholders
- **D.** Uppercase keywords

**7.** `[L2 · CompTIA-Sec+]` What is the purpose of a TPM chip paired with BitLocker?

- **A.** Boost Wi-Fi speed
- **B.** Bind disk decryption keys to verified hardware boot state
- **C.** Run Linux VMs
- **D.** Cool CPU cores

**8.** `[L1 · CompTIA-ITF+]` Which OS category prioritizes deterministic real-time deadlines on industrial gear?

- **A.** Mobile OS
- **B.** Desktop GUI
- **C.** Embedded / RTOS
- **D.** Workstation OS

**9.** `[L2 · CompTIA-A+]` In malware removal, what should happen right after identifying malware symptoms?

- **A.** Wipe the drive immediately
- **B.** Update printer firmware
- **C.** Post on social media
- **D.** Quarantine the infected system

**10.** `[L1 · RHCSA]` Where do standard Linux distributions record OS name and version metadata?

- **A.** /boot/efi
- **B.** C:\Windows\System32
- **C.** /tmp/version
- **D.** /etc/os-release

**11.** `[L1 · CompTIA-A+]` Which role uses MDM to remotely wipe lost corporate tablets?

- **A.** DNS server
- **B.** Hypervisor BIOS
- **C.** DHCP scope
- **D.** Mobile Device Management

**12.** `[L2 · CompTIA-Sec+]` Why should daily workstation users avoid logging in as Administrators?

- **A.** Prevents BitLocker
- **B.** Disables web browsers
- **C.** Admin accounts run slower
- **D.** Limits blast radius if malware executes

**13.** `[L1 · CompTIA-ITF+]` Which database component enforces valid parent-child relationships across tables?

- **A.** Foreign key
- **B.** View
- **C.** Trigger only
- **D.** Index

**14.** `[L1 · CompTIA-A+]` What does VirtualBox represent?

- **A.** Type-2 hosted hypervisor
- **B.** Embedded firmware
- **C.** Type-1 hypervisor
- **D.** Relational DB

---

## Teacher Answer Key & Certification Crosswalk

| Q | Answer | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **C** | L1 | `Cert: CompTIA-A+` | A+ 220-1101 | ESXi and Proxmox are Type-1 bare-metal hypervisors. |
| **Q2** | **A** | L1 | `Cert: CompTIA-A+` | A+ 220-1102 | At least one copy must sit offsite/offline. |
| **Q3** | **B** | L1 | `Cert: CompTIA-A+` | A+ 220-1102 | FileVault provides full-disk XTS-AES-128/256 encryption. |
| **Q4** | **C** | L2 | `Cert: CompTIA-ITF+` | ITF+ 2.3 | MIT is permissive; GPL/AGPL require derivative source sharing. |
| **Q5** | **D** | L2 | `Cert: CompTIA-A+` | A+ 220-1101 | If the host disk fails, snapshots fail with it. |
| **Q6** | **C** | L2 | `Cert: CompTIA-ITF+` | ITF+ 5.2 | Prepared parameters isolate data from SQL syntax. |
| **Q7** | **B** | L2 | `Cert: CompTIA-Sec+` | Security+ | TPM detects boot tampering and seals encryption keys. |
| **Q8** | **C** | L1 | `Cert: CompTIA-ITF+` | ITF+ 1.6 | RTOS guarantees strict timing for embedded hardware. |
| **Q9** | **D** | L2 | `Cert: CompTIA-A+` | A+ 220-1102 | Quarantining prevents lateral worm spread before remediation. |
| **Q10** | **D** | L1 | `Cert: RHCSA` | RH124 | /etc/os-release provides key=value OS metadata. |
| **Q11** | **D** | L1 | `Cert: CompTIA-A+` | A+ 220-1102 | MDM enforces mobile policies and remote wipe. |
| **Q12** | **D** | L2 | `Cert: CompTIA-Sec+` | Least Privilege | Standard accounts block system-wide persistence by default. |
| **Q13** | **A** | L1 | `Cert: CompTIA-ITF+` | ITF+ 5.2 | Foreign keys constrain references to valid primary keys. |
| **Q14** | **A** | L1 | `Cert: CompTIA-A+` | A+ 220-1101 | VirtualBox runs atop a host OS as a Type-2 hypervisor. |
