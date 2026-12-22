"""Lesson 5.1 Runnable Python Demo — Local Users, Groups, `/etc/passwd` & `/etc/shadow`, `chage` & `sudo`."""

print("[Unit 05 Worked Demo] /etc/passwd Parser Summary")
line = "secops:x:1002:1002:SecOps Admin:/home/secops:/bin/bash"
u, _, uid, gid, _, home, sh = line.split(":")
print(f"user={u} uid={uid} interactive={sh not in ('/sbin/nologin', '/bin/false')}")
