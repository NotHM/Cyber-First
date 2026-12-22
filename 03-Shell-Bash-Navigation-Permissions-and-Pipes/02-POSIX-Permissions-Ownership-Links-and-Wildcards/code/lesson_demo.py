"""Lesson 3.2 Runnable Python Demo — POSIX `rwx` Permissions, `setuid`/`setgid`/`sticky`, `umask`, Links & Wildcards."""

print("[Unit 03 Worked Demo] POSIX Mode Octal Decoder")
for mode in ("0750", "0640", "1777"):
    val = int(mode, 8)
    print(f"Mode {mode} -> owner={(val>>6)&7}, group={(val>>3)&7}, other={val&7}, special={val>>9}")
