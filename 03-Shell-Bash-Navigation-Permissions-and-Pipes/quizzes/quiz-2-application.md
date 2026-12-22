# Unit 03 Quiz 2 — Scenario Application & Troubleshooting (Bloom's L3–L5)

14 applied triage and lab-verification scenarios covering Shell & Bash Fundamentals: CLI Navigation, Permissions & Pipes.

---

**1.** `[L3 · RHCSA]` Convert `-rwsr-xr-x` to 4-digit octal.

- **A.** 2755
- **B.** 0755
- **C.** 1755
- **D.** 4755

**2.** `[L3 · RHCSA]` Convert `drwxrws---` to 4-digit octal.

- **A.** 1770
- **B.** 4770
- **C.** 0770
- **D.** 2770

**3.** `[L4 · RHCSA]` File `notes.txt` is owned by `alice:devs` with mode `0040`. Can `alice` read it?

- **A.** No: owner bits 000 deny alice immediately
- **B.** Only on macOS
- **C.** Yes via group devs
- **D.** Yes via other

**4.** `[L3 · RHCSA]` Compute default created file permissions when `umask` is `027`.

- **A.** 600
- **B.** 640
- **C.** 664
- **D.** 750

**5.** `[L3 · Shell-Bash]` Normalize path `/var/log/nginx/../audit/./auth.log`.

- **A.** /var/log/audit/auth.log
- **B.** /var/audit/auth.log
- **C.** /var/log/nginx/audit/auth.log
- **D.** /audit/auth.log

**6.** `[L4 · Shell-Bash]` Why does `cmd 2>&1 > out.txt` still print errors on the terminal?

- **A.** 2>&1 copies original terminal stdout BEFORE stdout points to out.txt
- **B.** out.txt is read-only
- **C.** stdout is closed
- **D.** stderr cannot redirect

**7.** `[L4 · Roadmap-Cyber]` What does `audit_directory_tree` flag on `/usr/local/bin/vim` with mode `4755`?

- **A.** Safe standard config
- **B.** World-writable
- **C.** Unexpected SUID privilege-escalation risk
- **D.** Sticky dir

**8.** `[L3 · Shell-Bash]` Compare `diff <(sort a.txt) <(sort b.txt)` vs creating temp files.

- **A.** Deletes both files
- **B.** Fails in Bash
- **C.** Process substitution feeds sorted streams via FDs cleanly
- **D.** Runs sequentially on disk

**9.** `[L3 · Shell-Bash]` Which command cleans `/var/log` logs using `grep AUTH_FAIL | awk '{print $3}' | sort | uniq -c | sort -nr`?

- **A.** Counts top failing field-3 items descending
- **B.** Sorts alphabetically ascending
- **C.** Prints passing lines only
- **D.** Deletes all log entries

**10.** `[L4 · RHCSA]` Why does `ls -l` show capital `S` (`rwS`) on `-rwSr-xr-x`?

- **A.** Encrypted file
- **B.** Symlink broken
- **C.** setuid bit set WITHOUT underlying user execute (x) bit
- **D.** Sticky bit active

**11.** `[L5 · CompTIA-Sec+]` An analyst runs `chmod 0777 api.key` to fix a permission error. Critique and remediate.

- **A.** Set `chmod 4777`
- **B.** Leave 0777
- **C.** Exposes private key to every local user; restrict to `chmod 0600`
- **D.** Move to `/tmp`

**12.** `[L5 · RHCSA]` Justify setting `chmod 1777` rather than `chmod 0777` on a shared dropbox directory.

- **A.** All share drops, yet only file owners can delete their own files
- **B.** Hides filenames
- **C.** Makes files SUID root
- **D.** Disables all writes

**13.** `[L4 · RHCSA]` Why should a hard link NEVER be used to link a file on `/boot` to `/home`?

- **A.** Hard links slow SATA
- **B.** Hard links delete permissions
- **C.** Hard links cannot span distinct mounted filesystems
- **D.** Only root can read hard links

**14.** `[L5 · Shell-Bash]` Design a single pipeline finding all `.conf` files in `/etc` without stderr Permission Denied noise.

- **A.** find /etc -name '*.conf' 2>/dev/null | sort
- **B.** ls /etc | rm
- **C.** chmod 777 /etc
- **D.** cat /etc/*.conf 1>/dev/null

---

## Teacher Answer Key & Certification Crosswalk

| Q | Answer | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **D** | L3 | `Cert: RHCSA` | RH124 U7 | Owner 's' adds setuid (4000) + x -> 4755. |
| **Q2** | **D** | L3 | `Cert: RHCSA` | RH124 U7 | Group 's' adds setgid (2000) -> 2770. |
| **Q3** | **A** | L4 | `Cert: RHCSA` | Precedence | POSIX checks owner first and stops without falling through to group. |
| **Q4** | **B** | L3 | `Cert: RHCSA` | RH124 U7 | 0666 & ~0027 = 0640 (rw-r-----). |
| **Q5** | **A** | L3 | `Cert: Shell-Bash` | Paths | `..` pops nginx and `.` stays current. |
| **Q6** | **A** | L4 | `Cert: Shell-Bash` | Redirection | Redirection evaluates left-to-right; put `> out.txt 2>&1`. |
| **Q7** | **C** | L4 | `Cert: Roadmap-Cyber` | GTFOBins | SUID on interactive editors like vim allows root shell escape. |
| **Q8** | **C** | L3 | `Cert: Shell-Bash` | Process Subst | <(cmd) streams directly without manual temp cleanup. |
| **Q9** | **A** | L3 | `Cert: Shell-Bash` | Pipelines | Counts unique values in column 3 sorted by highest frequency. |
| **Q10** | **C** | L4 | `Cert: RHCSA` | RH124 U7 | Capital S/T warns that special bit is set while execute bit is off. |
| **Q11** | **C** | L5 | `Cert: CompTIA-Sec+` | Hardening | Private keys must restrict read/write strictly to owner (`0600`). |
| **Q12** | **A** | L5 | `Cert: RHCSA` | RH124 U7 | Sticky bit preserves multi-user upload safety. |
| **Q13** | **C** | L4 | `Cert: RHCSA` | RH124 U3 | Inodes exist per-filesystem; cross-mount links require symbolic links. |
| **Q14** | **A** | L5 | `Cert: Shell-Bash` | Pipelines | Sending FD 2 to `/dev/null` keeps clean sorted paths on stdout. |
