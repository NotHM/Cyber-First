"""Lesson 5.2 Runnable Python Demo — Process Management (`ps`/`top`/`kill`/`jobs`) & `systemd` (`systemctl`)."""

print("[Unit 05 Worked Demo] /etc/passwd Parser Summary")
line = "secops:x:1002:1002:SecOps Admin:/home/secops:/bin/bash"
u, _, uid, gid, _, home, sh = line.split(":")
print(f"user={u} uid={uid} interactive={sh not in ('/sbin/nologin', '/bin/false')}")
