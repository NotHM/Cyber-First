# Unit 03 Summative 50-Question Mastery Exam (Zero Spoilers)

50 comprehensive items (`10 L1`, `10 L2`, `10 L3`, `10 L4`, `10 L5`). Teacher key is stored separately in [unit-test-50-answer-key.md](./unit-test-50-answer-key.md).

---

**1.** `[L1 · Shell-Bash]` What command prints your current working directory in Bash?

- **A.** pwd
- **B.** cd
- **C.** mv
- **D.** ls

**2.** `[L1 · Shell-Bash]` Which command creates an empty file or updates its timestamp?

- **A.** cat
- **B.** rmdir
- **C.** mkdir
- **D.** touch

**3.** `[L1 · Shell-Bash]` Which file descriptor number is standard output (stdout)?

- **A.** 0
- **B.** 255
- **C.** 2
- **D.** 1

**4.** `[L1 · Shell-Bash]` What numeric value represents Read permission (`r`) in `chmod`?

- **A.** 7
- **B.** 2
- **C.** 1
- **D.** 4

**5.** `[L1 · Shell-Bash]` What numeric value represents Write permission (`w`) in `chmod`?

- **A.** 2
- **B.** 8
- **C.** 1
- **D.** 4

**6.** `[L1 · Shell-Bash]` Which symbol connects stdout of one command to stdin of the next?

- **A.** $
- **B.** &
- **C.** |
- **D.** >

**7.** `[L1 · Shell-Bash]` Which command searches lines matching a pattern inside text files?

- **A.** du
- **B.** cp
- **C.** grep
- **D.** chmod

**8.** `[L1 · Shell-Bash]` Which command changes file user and group ownership?

- **A.** chmod
- **B.** chown
- **C.** ln
- **D.** umask

**9.** `[L1 · RHCSA]` Which directory holds user home directories on standard Linux systems?

- **A.** /var
- **B.** /sbin
- **C.** /home
- **D.** /etc

**10.** `[L1 · RHCSA]` Which command displays manual pages for Linux utilities?

- **A.** cat
- **B.** man
- **C.** helpme
- **D.** grep

**11.** `[L2 · RHCSA]` Contrast absolute paths and relative paths.

- **A.** Absolute works only for root
- **B.** Absolute starts with `/`; relative starts from current working directory
- **C.** They differ only on macOS
- **D.** Relative starts with `/`

**12.** `[L2 · Shell-Bash]` How does `rm -i` differ from `rm -f`?

- **A.** -f prompts twice
- **B.** Both print backups
- **C.** -i deletes directories recursively
- **D.** -i prompts confirmation; -f forces deletion silently

**13.** `[L2 · Shell-Bash]` Contrast `2>` and `2>>` redirection.

- **A.** 2> overwrites stderr target; 2>> appends stderr target
- **B.** Identical
- **C.** 2>> deletes errors
- **D.** 2> redirects stdin

**14.** `[L2 · RHCSA]` Explain what `setuid` (`4xxx`) does on an executable binary.

- **A.** Forces group inheritance
- **B.** Compresses binary
- **C.** Runs process under file owner's Effective UID
- **D.** Prevents deletion in /tmp

**15.** `[L2 · CompTIA-Sec+]` Why can `chmod 0640 config.env` protect secrets better than `0644`?

- **A.** Blocks owner reads
- **B.** Encrypts file with AES
- **C.** Removes read access from world (`Others`)
- **D.** Sets sticky bit

**16.** `[L2 · RHCSA]` How does a hard link behave when you delete the original filename?

- **A.** OS crashes
- **B.** Symlink breaks
- **C.** Link count drops by 1; data stays intact via surviving link
- **D.** Data vanishes immediately

**17.** `[L2 · Shell-Bash]` Contrast `head -n 5` and `tail -n 5`.

- **A.** Identical
- **B.** tail edits files
- **C.** head reverses order
- **D.** head shows first 5 lines; tail shows last 5 lines

**18.** `[L2 · Shell-Bash]` Why use `tr -d '\r'` on scripts copied from Windows?

- **A.** Strips CRLF carriage returns that break Linux shebangs
- **B.** Runs shellcheck
- **C.** Encrypts newlines
- **D.** Converts tabs to spaces

**19.** `[L2 · Shell-Bash]` Explain brace expansion `mkdir -p logs/{auth,web,fw}`.

- **A.** Creates one folder with commas
- **B.** Deletes logs/
- **C.** Searches files
- **D.** Creates logs/auth, logs/web, logs/fw in one command

**20.** `[L2 · Shell-Bash]` Why is `dash` often symlinked at `/bin/sh` while interactive logins use `bash`/`zsh`?

- **A.** dash boots faster and uses tiny memory for POSIX init scripts
- **B.** zsh cannot run loops
- **C.** dash supports GUI
- **D.** bash lacks pipes

**21.** `[L3 · RHCSA]` Convert `drwxrwxrwt` to 4-digit octal.

- **A.** 4777
- **B.** 2777
- **C.** 1777
- **D.** 0777

**22.** `[L3 · Shell-Bash]` Convert octal `0750` to symbolic mode (excluding file type).

- **A.** rw-r-----
- **B.** r-xr-x---
- **C.** rwxrwxr-x
- **D.** rwxr-x---

**23.** `[L3 · RHCSA]` What octal mode results from `umask 022` on a newly created directory?

- **A.** 755
- **B.** 750
- **C.** 644
- **D.** 700

**24.** `[L3 · Shell-Bash]` What does `normalize_posix_path('/var/log/nginx', '../audit/./auth.log')` return?

- **A.** /var/audit/auth.log
- **B.** /var/log/audit/auth.log
- **C.** /var/log/nginx/audit/auth.log
- **D.** /auth.log

**25.** `[L3 · Shell-Bash]` Which pipeline extracts sorted unique users from colon-delimited `/etc/passwd`?

- **A.** cut -d: -f1 /etc/passwd | sort -u
- **B.** wc -c /etc/passwd
- **C.** chmod +x /etc/passwd
- **D.** grep 1 /etc/passwd

**26.** `[L3 · Shell-Bash]` Which `sed` command prints lines replacing every IP `10.0.0.1` with `[REDACTED]`?

- **A.** sed 's/10\.0\.0\.1/[REDACTED]/g'
- **B.** cat -r
- **C.** tr '10.0.0.1' 'X'
- **D.** sed 'd/10.0.0.1/'

**27.** `[L3 · Shell-Bash]` Which command counts ONLY lines containing `FAILED` in `auth.log`?

- **A.** ls -l auth.log
- **B.** grep -c 'FAILED' auth.log
- **C.** tail auth.log
- **D.** uniq auth.log

**28.** `[L3 · RHCSA]` How do you copy directory `src` preserving permissions and timestamps into `dst`?

- **A.** touch dst
- **B.** ln src dst
- **C.** cp -a src dst
- **D.** mv src dst

**29.** `[L3 · Shell-Bash]` Which command redirects BOTH stdout and stderr into `build.log` safely?

- **A.** cmd 2>&1 > build.log
- **B.** cmd | build.log
- **C.** cmd > build.log 2>&1
- **D.** cmd < build.log

**30.** `[L3 · Shell-Bash]` In `awk '{print $1, $NF}'`, what does `$NF` print?

- **A.** Last column on each line
- **B.** First column
- **C.** File size
- **D.** Line number

**31.** `[L4 · RHCSA]` Owner `bob` owns `report.csv` (`bob:sec`, mode `0060`). When `bob` runs `cat report.csv`, what happens?

- **A.** Succeeds via group sec
- **B.** Permission denied!
- **C.** Deletes file
- **D.** Succeeds via root

**32.** `[L4 · Shell-Bash]` An engineer runs `grep FAIL log | uniq -c` and sees duplicate IPs listed separately. Why?

- **A.** Missing `sort` before `uniq -c`
- **B.** uniq counts words only
- **C.** grep fails on pipes
- **D.** awk required first

**33.** `[L4 · Shell-Bash]` A script runs `ls /nonexistent 2>&1 > /tmp/out` and an error still hits the screen. Why?

- **A.** /tmp is read-only
- **B.** 2>&1 bound stderr to screen BEFORE `>` moved stdout to /tmp/out
- **C.** ls ignores stderr
- **D.** Pipes broke

**34.** `[L4 · CompTIA-Sec+]` An audit finds `/usr/local/bin/backup` with mode `4777`. What are the TWO severe flaws?

- **A.** Missing read bit
- **B.** Wrong extension
- **C.** SUID root + world-writable: any local user overwrites for root
- **D.** Requires sticky bit

**35.** `[L4 · RHCSA]` Why did `ln /var/log/a.log /mnt/usb/a.log` fail with `Invalid cross-device link`?

- **A.** a.log is too large
- **B.** USB lacks x bit
- **C.** Need `ln -f`
- **D.** Hard links cannot cross distinct filesystems/mounts

**36.** `[L4 · RHCSA]` A file displays `-rw-r-Sr--` (capital `S` in group position). What does that tell you?

- **A.** setgid is enabled without group execute (`x`)
- **B.** File is world-writable
- **C.** File is broken symlink
- **D.** Sticky bit is active

**37.** `[L4 · Shell-Bash]` Why does `rm *.tmp` fail cleanly with `No such file` or expand dangerously with `*.tmp`?

- **A.** tmp files are SUID
- **B.** Wildcards only work in zsh
- **C.** Files starting with `-` look like flags unless guarded by `--`
- **D.** Bash bans rm

**38.** `[L4 · Roadmap-Cyber]` Why does `audit_directory_tree` exempt `/usr/bin/passwd` from `suid_risks` while flagging `/usr/local/bin/vim`?

- **A.** vim lacks group read
- **B.** vim is slower
- **C.** passwd updates /etc/shadow safely; SUID vim spawns a root shell
- **D.** passwd is a directory

**39.** `[L4 · RHCSA]` A user cannot list filenames in `dir/` (`mode 0311`: `-wx--x--x`) even though they can `cat dir/known.txt`. Why?

- **A.** Execute `x` traverses to known names; Read `r` lists directory
- **B.** known.txt is SUID
- **C.** Linux bug
- **D.** cat ignores permissions

**40.** `[L4 · Shell-Bash]` Trace `find /tmp -type f -mtime +7 -print0 | xargs -0 rm -f`. Why `-print0` and `-0`?

- **A.** Sets sticky bit
- **B.** Safely handles filenames containing spaces or newlines via NUL separators
- **C.** Runs 7 threads
- **D.** Compresses output

**41.** `[L5 · RHCSA]` Design `/srv/team-logs` permissions: `secops` shares & inherits group, others blocked.

- **A.** chmod 2770 /srv/team-logs && chgrp secops /srv/team-logs
- **B.** chmod 0644 /srv/team-logs
- **C.** chmod 4755 /srv/team-logs
- **D.** chmod 777 /srv/team-logs

**42.** `[L5 · CompTIA-Sec+]` Defend using least-privilege permissions (`0640`/`0750`) + `umask 027` on production web servers.

- **A.** Blocks unprivileged users and breached services from reading keys
- **B.** Speeds up CPU clock
- **C.** Replaces backups
- **D.** Eliminates TLS

**43.** `[L5 · Shell-Bash]` An incident responder needs top 5 offending IPs from a 10 GB log quickly without loading into GUI editors.

- **A.** cat huge.log
- **B.** Open in LibreOffice
- **C.** grep 'AUTH_FAIL' huge.log | awk '{print $3}'|sort|uniq -c|sort -nr
- **D.** chmod 000 huge.log

**44.** `[L5 · Shell-Bash]` Evaluate replacing `cat file | grep pattern` with `grep pattern file`.

- **A.** Changes exit code
- **B.** cat encrypts stdin
- **C.** grep fails without cat
- **D.** Avoids unnecessary pipe/process fork (`UUOC`)

**45.** `[L5 · Roadmap-Cyber]` Why audit every SUID/SGID binary on Linux hosts weekly and diff against a known-good baseline?

- **A.** Fixes NTP drift
- **B.** Detects attacker persistence backdoors planted as hidden SUID shells
- **C.** Speeds up grep
- **D.** Increases disk space

**46.** `[L5 · RHCSA]` Select the safest shared scratch folder mode on multi-user compute nodes.

- **A.** 0777
- **B.** 0000
- **C.** 1777
- **D.** 4777

**47.** `[L5 · RHCSA]` Justify using `command -v` or `man` pages locally during air-gapped incident response.

- **A.** Air-gapped hosts lack internet; `man` matches installed versions
- **B.** man pages auto-patch CVEs
- **C.** Web search is illegal
- **D.** Saves battery

**48.** `[L5 · CompTIA-Sec+]` An analyst discovers `chmod 0644 /etc/shadow` on a lab host. Assess severity & fix.

- **A.** Set `0777`
- **B.** Ignore it
- **C.** CRITICAL: leaks hashes locally; restore `0640`/`0000` root:shadow
- **D.** LOW: hashes cannot be cracked

**49.** `[L5 · Roadmap-Cyber]` Why store structured logs space/colon consistently rather than arbitrary prose?

- **A.** Enables deterministic `awk`/`cut`/`grep` triage and SIEM field ingestion
- **B.** Required by BIOS
- **C.** Saves 1 byte
- **D.** Prevents `sort`

**50.** `[L5 · RHCSA]` Recommend how a team should handle a legacy SUID script that cannot drop root safely.

- **A.** Disable passwords
- **B.** Move to /tmp
- **C.** Replace SUID wrapper with scoped, logged `sudoers` rule
- **D.** Keep chmod 4777
