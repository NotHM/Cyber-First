# Unit 08 Post-Unit Summative Evaluation (Zero Spoilers)

> **Purpose:** Measure mastery after completing all 5 lessons, Bash/Python TDD labs, and Demo Day.

**1.** `[L3]` Compute network & broadcast addresses for `192.168.10.99/26`.
- A. .64 and .127
- B. .0 and .255
- C. .96 and .111
- D. .65 and .126

**2.** `[L3]` How many usable host IPs exist inside a `/27` IPv4 subnet?
- A. 14
- B. 30
- C. 62
- D. 126

**3.** `[L3]` Allocate VLSM from `10.20.0.0/24` for `LAN_A (100)`, `LAN_B (25)`, `WAN (2)`. Result?
- A. /25 (.0), /27 (.128), /30 (.160)
- B. /24, /25, /26
- C. /26 (.0), /26 (.64), /28 (.128)
- D. /30 (.0), /27 (.4), /25 (.36)

**4.** `[L3]` Compress `2001:0db8:0000:0000:0000:0042:0000:0001` validly.
- A. 2001:db8::42:0:1
- B. 2001:db8::42::1
- C. 2001:db8:0:0:0:42::1
- D. 2001::db8:42:0:1

**5.** `[L3]` What does `compute_ipv4_subnet('172.16.4.15/28')['wildcard']` return?
- A. 255.255.255.240
- B. 0.0.0.15
- C. 0.0.0.31
- D. 0.0.0.255

**6.** `[L4]` A workstation gets `169.254.99.4`, can ping `127.0.0.1`, and cannot reach the router. Diagnose!
- A. Nic driver broken
- B. DHCP server unreachable / failed DORA (APIPA fallback)
- C. Wrong DNS TXT
- D. TCP port 443 blocked

**7. Transfer Prompt:** Summarize one real failure prevented by your verified Unit Lab test suite.
