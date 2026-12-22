"""Lesson 3.3 Runnable Python Demo — Streams (`0/1/2`), Redirection, Pipes, Substitution & `grep`/`sed`/`awk`."""

print("[Unit 03 Worked Demo] POSIX Mode Octal Decoder")
for mode in ("0750", "0640", "1777"):
    val = int(mode, 8)
    print(f"Mode {mode} -> owner={(val>>6)&7}, group={(val>>3)&7}, other={val&7}, special={val>>9}")
