# Unit 07 Post-Unit Summative Evaluation (Zero Spoilers)

> **Purpose:** Measure mastery after completing all 5 lessons, Bash/Python TDD labs, and Demo Day.

**1.** `[L3]` A campus warehouse sits 320 meters away across electrical switchgear. Which cable must you specify?
- A. Cat6a UTP
- B. Multi-Mode Fiber (MMF)
- C. USB-C
- D. Cat5

**2.** `[L3]` Compute redundant links required for a 6-router full mesh (`n*(n-1)/2`).
- A. 12
- B. 15
- C. 18
- D. 30

**3.** `[L3]` Host A (`Gi0/1`) sends to unknown MAC `BB:BB`; B replies from `Gi0/2`. Switch actions?
- A. FLOOD_EXCEPT:Gi0/1 then FORWARD:Gi0/1
- B. DROP then FLOOD
- C. FORWARD:Gi0/2 then DROP
- D. ROUTE then DROP

**4.** `[L3]` What does `extract_mac_oui('aa:1b:2c:99:88:77')` return?
- A. AA:1B:2C
- B. 99:88:77
- C. aa:1b:2c
- D. AA1B

**5.** `[L4]` Inspect ARP table: `10.0.0.1 -> 00:11:22:33:44:55` and `10.0.0.1 -> DE:AD:BE:EF:00:01`. What attack is active?
- A. DDoS flood
- B. ARP Cache Poisoning / MITM
- C. SQL Injection
- D. RAID failure

**6.** `[L4]` Why did `simulate_cam_switch` output `DROP_SAME_PORT:Gi0/1` when src & dst MACs both live on `Gi0/1`?
- A. Destination shares the same `Gi0/1` segment, avoiding duplicate echoes
- B. Switch crashed
- C. MAC is broadcast
- D. CRC error

**7. Transfer Prompt:** Summarize one real failure prevented by your verified Unit Lab test suite.
