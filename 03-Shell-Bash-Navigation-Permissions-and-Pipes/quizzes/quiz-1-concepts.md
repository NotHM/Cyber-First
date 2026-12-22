# Unit 03 Quiz 1 — Core Concepts & Mental Models (Bloom's L1–L2)

14 certification-aligned conceptual items covering Shell & Bash Fundamentals: CLI Navigation, Permissions & Pipes.

---

**1.** `[L1 · Shell-Bash]` Which file descriptor number represents standard error (stderr)?

- **A.** 0
- **B.** 3
- **C.** 2
- **D.** 1

**2.** `[L1 · Shell-Bash]` What does `chmod 750 script.sh` grant to the file's group?

- **A.** r-x
- **B.** rwx
- **C.** ---
- **D.** rw-

**3.** `[L1 · RHCSA]` Which special bit makes new files in a directory inherit the directory's group?

- **A.** immutable
- **B.** setgid (2000)
- **C.** sticky (1000)
- **D.** setuid (4000)

**4.** `[L1 · RHCSA]` Which special bit protects `/tmp` (1777) so users cannot delete each other's files?

- **A.** setuid
- **B.** umask
- **C.** setgid
- **D.** sticky bit

**5.** `[L2 · Shell-Bash]` Why must `sort` run BEFORE `uniq -c`?

- **A.** uniq ignores numbers
- **B.** sort adds line numbers
- **C.** uniq requires root
- **D.** uniq collapses only consecutive identical lines

**6.** `[L1 · RHCSA]` Which directory in the Linux FHS stores system configuration files?

- **A.** /etc
- **B.** /dev
- **C.** /tmp
- **D.** /bin

**7.** `[L2 · RHCSA]` What happens to a symbolic link if its target file is deleted?

- **A.** Inode doubles
- **B.** Link keeps file data alive
- **C.** Symlink becomes broken/dangling
- **D.** Kernel recreates target

**8.** `[L2 · RHCSA]` Which permission allows a user to `cd` into a directory?

- **A.** Write (w)
- **B.** Execute (x)
- **C.** Sticky (t)
- **D.** Read (r)

**9.** `[L1 · Shell-Bash]` What does `>>` do compared to `>`?

- **A.** Appends stdout without truncating existing file
- **B.** Deletes file first
- **C.** Pipes to grep
- **D.** Redirects stderr only

**10.** `[L1 · Shell-Bash]` Which tool views a huge log file page-by-page without loading everything at once?

- **A.** mkdir
- **B.** less
- **C.** touch
- **D.** cat

**11.** `[L1 · RHCSA]` Which man page section documents configuration file formats like `/etc/passwd`?

- **A.** Section 1
- **B.** Section 3
- **C.** Section 5
- **D.** Section 8

**12.** `[L1 · Shell-Bash]` Which modern shell syntax captures command output cleanly and nests safely?

- **A.** ${cmd}
- **B.** $(cmd)
- **C.** `cmd`
- **D.** <(cmd)

**13.** `[L1 · Shell-Bash]` What does `wc -l` count?

- **A.** Word length
- **B.** Unique users
- **C.** Number of lines
- **D.** Character bytes

**14.** `[L1 · Shell-Bash]` Which wildcard matches exactly ONE character in Bash?

- **A.** {1}
- **B.** *
- **C.** ?
- **D.** %

---

## Teacher Answer Key & Certification Crosswalk

| Q | Answer | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **C** | L1 | `Cert: Shell-Bash` | Streams | FD 0=stdin, 1=stdout, 2=stderr. |
| **Q2** | **A** | L1 | `Cert: Shell-Bash` | Permissions | 5 = 4 (read) + 1 (execute) = r-x. |
| **Q3** | **B** | L1 | `Cert: RHCSA` | RH124 U7 | setgid (2xxx) on directories propagates group ownership. |
| **Q4** | **D** | L1 | `Cert: RHCSA` | RH124 U7 | Sticky bit restricts file deletion in world-writable directories. |
| **Q5** | **D** | L2 | `Cert: Shell-Bash` | Pipelines | Non-adjacent duplicates go unmerged without prior sorting. |
| **Q6** | **A** | L1 | `Cert: RHCSA` | RH124 U3 | /etc holds host-specific configuration files. |
| **Q7** | **C** | L2 | `Cert: RHCSA` | RH124 U3 | Symlinks store paths, whereas hard links share the inode. |
| **Q8** | **B** | L2 | `Cert: RHCSA` | RH124 U7 | Execute (x) on a directory grants traversal access. |
| **Q9** | **A** | L1 | `Cert: Shell-Bash` | Redirection | `>` overwrites; `>>` appends. |
| **Q10** | **B** | L1 | `Cert: Shell-Bash` | View & Search | less pages large logs interactively. |
| **Q11** | **C** | L1 | `Cert: RHCSA` | RH124 U4 | Section 5 covers file formats and conventions. |
| **Q12** | **B** | L1 | `Cert: Shell-Bash` | Substitution | $(cmd) is modern POSIX command substitution. |
| **Q13** | **C** | L1 | `Cert: Shell-Bash` | Analysis | wc -l counts newline-delimited lines. |
| **Q14** | **C** | L1 | `Cert: Shell-Bash` | Wildcards | `?` matches any single filename character. |
