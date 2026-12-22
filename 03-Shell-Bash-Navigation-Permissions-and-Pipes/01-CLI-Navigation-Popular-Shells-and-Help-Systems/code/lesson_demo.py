"""Lesson 3.1 Runnable Python Demo — Popular Shells, FHS Hierarchy, Navigation, Aliases & Help (`man`/`info`)."""

print("[Unit 03 Worked Demo] POSIX Mode Octal Decoder")
for mode in ("0750", "0640", "1777"):
    val = int(mode, 8)
    print(f"Mode {mode} -> owner={(val>>6)&7}, group={(val>>3)&7}, other={val&7}, special={val>>9}")
