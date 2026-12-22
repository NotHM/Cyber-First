# Unit 02 Quiz 2 — Scenario Application & Troubleshooting (Bloom's L3–L5)

14 applied triage and lab-verification scenarios covering Operating Systems, Virtualization & Endpoint Hardening.

---

**1.** `[L3 · CompTIA-A+]` A server has 32 GB RAM and reserves 4 GB for HostOS. Three 10 GB VMs are requested. Result?

- **A.** Fits with 4 GB spare
- **B.** Fails CPU check only
- **C.** Fits with 2 GB spare
- **D.** Overcommits by 2 GB

**2.** `[L3 · CompTIA-A+]` Given host_ram=64, reserve=4, per_vm=8, how many full VMs fit?

- **A.** 7
- **B.** 8
- **C.** 6
- **D.** 9

**3.** `[L3 · CompTIA-Sec+]` An endpoint passes disk_encryption, firewall, updates, and user, missing MFA. Score (out of 5)?

- **A.** 60%
- **B.** 80%
- **C.** 100%
- **D.** 90%

**4.** `[L3 · CompTIA-ITF+]` Which SQL statement safely queries hosts with patch_level < target?

- **A.** cur.execute('... < ' + str(t))
- **B.** cur.execute('... < ?', (t,))
- **C.** cur.execute(f'... < {t}')
- **D.** eval(sql)

**5.** `[L4 · CompTIA-ITF+]` A company statically links a GPL-3.0 library into a paid closed binary without publishing source. Violation?

- **A.** Only on Windows
- **B.** No, GPL allows closed binaries
- **C.** Yes, violates GPL-3.0 copyleft disclosure
- **D.** Only if written in Python

**6.** `[L4 · CompTIA-A+]` After disabling System Restore and scanning in Safe Mode, malware reappears after reboot. Missing step?

- **A.** Disable BitLocker
- **B.** Check tasks/startup keys & re-enable System Restore post-scan
- **C.** Skip backups
- **D.** Open PSU

**7.** `[L4 · Shell-Bash]` Why does `awk -F= '$1 == "ID" {gsub(/"/, "", $2); print $2}'` strip quotes?

- **A.** To convert to binary
- **B.** ID values in os-release are often quoted
- **C.** awk crashes on letters
- **D.** To trigger sudo

**8.** `[L4 · CompTIA-A+]` A classroom hypervisor runs 8 VMs on 4 CPU cores with 4 GB free RAM. Sluggish UI indicates?

- **A.** Overcommitted vCPU contention
- **B.** Missing PDF viewer
- **C.** RAID 1 mirroring
- **D.** Too much ECC RAM

**9.** `[L5 · CompTIA-Sec+]` Evaluate storing mobile lab laptops unencrypted vs BitLocker+TPM for field trips.

- **A.** No difference on SSDs
- **B.** BitLocker+TPM prevents offline disk extraction if stolen
- **C.** TPM prevents phishing
- **D.** Unencrypted is faster

**10.** `[L5 · CompTIA-A+]` When migrating a legacy Windows 7 control app to Windows 11, safest strategy?

- **A.** Use Telnet
- **B.** Turn off UAC
- **C.** Disable firewall and run as Admin
- **D.** Isolate inside a non-networked VM or compatibility sandbox

**11.** `[L5 · CompTIA-A+]` A small studio stores backups on an external USB drive plugged into the same PC 24/7. Critique.

- **A.** Fails offsite/offline isolation; ransomware encrypts plugged USB
- **B.** Meets Type-1 hypervisor rule
- **C.** Valid only on APFS
- **D.** Satisfies 3-2-1 completely

**12.** `[L4 · Shell-Bash]` What does `verify_backup_321 3 1 1` return and why?

- **A.** Deletes snapshots
- **B.** Prints rhel
- **C.** Non-zero (fails media diversity >= 2)
- **D.** 0 (passes)

**13.** `[L5 · RHCSA]` Which OS model grants central administrators total control over kernel patches & telemetry?

- **A.** Linux Server (RHEL/Ubuntu)
- **B.** Guest browser
- **C.** Mobile closed iOS
- **D.** Closed embedded kiosk

**14.** `[L4 · CompTIA-A+]` After a BIOS/UEFI firmware update, BitLocker prompts for a 48-digit recovery key. Why?

- **A.** PCR measurements in TPM changed legitimately
- **B.** Hard drive failed completely
- **C.** User forgot password
- **D.** RAM lost power

---

## Teacher Answer Key & Certification Crosswalk

| Q | Answer | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **D** | L3 | `Cert: CompTIA-A+` | VM Sizing | Usable is 28 GB; 30 GB requested exceeds usable RAM by 2 GB. |
| **Q2** | **A** | L3 | `Cert: CompTIA-A+` | VM Sizing | (64 - 4) // 8 = 60 // 8 = 7 VMs. |
| **Q3** | **B** | L3 | `Cert: CompTIA-Sec+` | Domain: Lab | 4 of 5 controls = 80%. |
| **Q4** | **B** | L3 | `Cert: CompTIA-ITF+` | ITF+ 5.2 | Parameterized tuple binding blocks SQL injection. |
| **Q5** | **C** | L4 | `Cert: CompTIA-ITF+` | ITF+ 2.3 | GPL-3.0 requires source release when distributing derivatives. |
| **Q6** | **B** | L4 | `Cert: CompTIA-A+` | A+ 220-1102 | Persistence mechanisms and infected restore points reinfect systems. |
| **Q7** | **B** | L4 | `Cert: Shell-Bash` | Bash Text | Handles both ID=ubuntu and ID="rhel" cleanly. |
| **Q8** | **A** | L4 | `Cert: CompTIA-A+` | A+ 220-1101 | vCPU contention and memory pressure cause severe VM jitter. |
| **Q9** | **B** | L5 | `Cert: CompTIA-Sec+` | Data at Rest | Full-disk encryption renders stolen laptop drives unreadable. |
| **Q10** | **D** | L5 | `Cert: CompTIA-A+` | A+ 220-1102 | Isolating legacy EOL apps in VMs protects the host OS. |
| **Q11** | **A** | L5 | `Cert: CompTIA-A+` | Backups | Always keep at least one backup offline/air-gapped or offsite. |
| **Q12** | **C** | L4 | `Cert: Shell-Bash` | Domain: Lab | Only 1 media type fails the '2 different media' requirement. |
| **Q13** | **A** | L5 | `Cert: RHCSA` | OS Selection | Open-source server Linux gives complete CLI control and auditability. |
| **Q14** | **A** | L4 | `Cert: CompTIA-A+` | A+ 220-1102 | TPM detects boot chain changes across firmware updates and pauses auto-unlock. |
