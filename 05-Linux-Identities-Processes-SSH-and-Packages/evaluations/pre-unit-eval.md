# Unit 05 Pre-Unit Baseline Diagnostic (Zero Spoilers)

> **Purpose:** Establish your Day 1 baseline before instruction begins so your growth (Hake's normalized gain `<g>`) can be measured accurately.

Answer cleanly on paper or turn-in sheet without guessing tools:

**1.** Which file stores salted Linux password hashes accessible only to root?
- A. /etc/passwd
- B. /etc/shadow
- C. /etc/group
- D. /etc/skel

**2.** Which command adds user `ops` to `wheel` without overwriting existing groups?
- A. usermod -G wheel ops
- B. usermod -aG wheel ops
- C. groupadd ops
- D. chown wheel ops

**3.** Which SSH algorithm is preferred over legacy RSA-1024 for new keypairs?
- A. DSA
- B. Ed25519
- C. RC4
- D. DES

**4.** Which command enables AND immediately starts `nginx.service` under systemd?
- A. systemctl start nginx
- B. systemctl enable --now nginx
- C. systemctl reload nginx
- D. systemctl mask nginx

**5.** Why should `/etc/sudoers` ALWAYS be edited using `visudo`?
- A. Encrypts /etc/sudoers
- B. Runs syntax checks before saving to prevent lockout
- C. Restarts sshd
- D. Deletes root password

**6.** Which signal requests graceful process shutdown before resorting to SIGKILL (-9)?
- A. SIGSTOP (19)
- B. SIGTERM (15)
- C. SIGHUP (1)
- D. SIGINT (2)

**7. Confidence Self-Check (`1–5`):** Rate your readiness on Linux Identities, Processes, Services, OpenSSH & Packages: `[ 1 | 2 | 3 | 4 | 5 ]`
