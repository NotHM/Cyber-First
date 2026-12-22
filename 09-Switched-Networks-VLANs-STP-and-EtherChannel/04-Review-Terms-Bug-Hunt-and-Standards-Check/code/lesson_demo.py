"""Lesson 9.4 Runnable Python Demo — Unit 09 Review, Vocabulary Terms, Bug Hunt & CCNA SRWE Check."""

print("[Unit 09 Worked Demo] STP Bridge ID Ordering")
switches = [(32768, "0000.1111.2222", "SW-ACC"), (4096, "00aa.bbcc.ddee", "SW-CORE")]
print("Root Bridge Elected:", min(switches)[2])
