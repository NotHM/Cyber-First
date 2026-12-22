# Cyber-First Audio Episode 06: Linux Automation, Logging, Storage, SELinux, Firewalld & Containers

> Spoken-word narrative episode formatted cleanly for offline TTS synthesis or student read-along (zero code blocks, zero raw syntax dumps).

## Opening Story & Engineering Challenge

Welcome to Cyber-First, Episode Six! Today we level up from basic Linux admin into Red Hat RH134 automation, kernel confinement, and forensic resiliency. Picture deploying a shiny web portal onto a Red Hat server: you move files from your home folder to the web root, open port four-four-three, test it, reboot—and suddenly hit a wall of permission errors while your logs vanish into thin air! [PAUSE 2s] Three core mechanics explain why. First, moving files preserves their old home-directory SELinux label, so SELinux Mandatory Access Control blocks the web server from reading them even when chmod looks fine. Never surrender by disabling SELinux—fix the context with restorecon or toggle a persistent boolean! Second, always add the permanent flag and reload firewalld so open ports survive reboots, and label custom ports explicitly for SELinux. Third, create the persistent journal directory and keep chronyd NTP clock sync running so logs survive crashes with trustworthy timestamps across your entire fleet. Combine cron or systemd timers, verified tar and rsync backups, UUID fstab entries, and rootless Podman containers, and your Linux infrastructure runs hardened from boot to shutdown! [PAUSE 2s]

## Key Concept Audio Flashcards

Next concept: SELinux Enforcing vs Permissive vs Disabled. Enforcing blocks & logs AVC denials; Permissive logs denials without blocking (debugging only); Disabled turns MAC off. [PAUSE 2s]

Next concept: restorecon -Rv /var/www/html. Relabels files recursively to match official SELinux policy contexts (fixes mv context carryover!). [PAUSE 2s]

Next concept: Why mv Breaks SELinux While cp Works. mv preserves source label (e.g. user_home_t); cp inherits destination parent folder's default label (httpd_sys_content_t). [PAUSE 2s]

Next concept: setsebool -P httpd_can_network_connect on. Toggles runtime SELinux boolean persistently (-P) without disabling Enforcing policy. [PAUSE 2s]

Next concept: semanage port -a -t http_port_t -p tcp 8443. Permits httpd_t processes to bind custom TCP port 8443 under SELinux port labeling. [PAUSE 2s]

Next concept: firewall-cmd --permanent --add-service=https. Writes rule to persistent firewalld zone config; requires --reload to take effect. [PAUSE 2s]


## Closing Recall Challenge

Before opening your code editor or notebook, summarize out loud the primary safety boundary, key commands, and verification test you must pass in Unit 06. [PAUSE 4s] You are ready to build and verify!
