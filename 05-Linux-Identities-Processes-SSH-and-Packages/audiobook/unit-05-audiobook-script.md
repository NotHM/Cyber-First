# Cyber-First Audio Episode 05: Linux Identities, Processes, Services, OpenSSH & Packages

> Spoken-word narrative episode formatted cleanly for offline TTS synthesis or student read-along (zero code blocks, zero raw syntax dumps).

## Opening Story & Engineering Challenge

Welcome to Cyber-First Volume Two, Episode Five! We leave single-laptop basics behind and step into Enterprise Linux System Administration, aligned to Red Hat RH124 and shell system admin. Picture walking onto an incident bridge at eight A.M.: an unknown background process is burning ninety-six percent CPU, someone planted a hidden superuser account inside the passwd file with user ID zero, and SSH logs show fourteen thousand overnight password guesses against root. [PAUSE 2s] First, master identity separation. The passwd file holds public account metadata so tools can translate numbers to names, while salted password hashes live locked inside shadow for root eyes only. Never share the root login—force operators into personal accounts elevated through visudo-checked sudo rules so every command leaves a crisp audit trail, and lock daemon accounts with nologin shells. Next, manage runaway programs gracefully: try SIGTERM fifteen before SIGKILL nine, watch load averages against your core count, and manage persistent daemons through systemctl. Finally, lock OpenSSH down hard with Ed25519 keys, root login disabled, password authentication turned off, and always run sshd syntax test before reloading over a live remote connection! [PAUSE 2s]

## Key Concept Audio Flashcards

Next concept: /etc/passwd vs /etc/shadow. /etc/passwd holds public user metadata (7 colon fields); /etc/shadow locks salted password hashes for root only. [PAUSE 2s]

Next concept: UID 0 Meaning. User ID 0 always represents the Linux superuser (root) regardless of username string. [PAUSE 2s]

Next concept: /sbin/nologin Shell. Rejects interactive logins politely while allowing daemon/service accounts to own files and run services. [PAUSE 2s]

Next concept: visudo Safety Benefit. Validates /etc/sudoers syntax before saving so a typo never breaks administrative sudo access. [PAUSE 2s]

Next concept: chage -M 90 -E ... user. Configures password expiration policy (max age, warning days, lock date) for local Linux users. [PAUSE 2s]

Next concept: usermod -aG wheel alice. Appends (-a) user alice to supplementary group wheel WITHOUT removing existing groups. [PAUSE 2s]


## Closing Recall Challenge

Before opening your code editor or notebook, summarize out loud the primary safety boundary, key commands, and verification test you must pass in Unit 05. [PAUSE 4s] You are ready to build and verify!
