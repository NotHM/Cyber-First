# Unit 11 Post-Unit Summative Evaluation (Zero Spoilers)

> **Purpose:** Measure mastery after completing all 5 lessons, Bash/Python TDD labs, and Demo Day.

**1.** `[L3]` In `lookup_longest_prefix`, routes are `10.0.0.0/8(AD 1)`, `10.50/16(110)`, `10.50.1/24(110)`. Dest `10.50.1.99`?
- A. 10.0.0.0/8
- B. 10.50.1.0/24 (highest prefixlen=24)
- C. 10.50.0.0/16
- D. None

**2.** `[L3]` In `lookup_longest_prefix`, both Static (`AD=1`) and OSPF (`AD=110`) match `10.50.1.0/24`. Winner?
- A. OSPF (ad=110)
- B. Static (ad=1)
- C. Higher metric
- D. Fails

**3.** `[L3]` Run `shortest_path_ospf` where `R1->R2=10`, `R1->R3=2`, `R3->R2=3`. Shortest distance `R1` to `R2`?
- A. 10
- B. 5 (R1->R3->R2)
- C. 3
- D. 2

**4.** `[L3]` Two OSPF peers share Area 0, timers 10/40, subnet, yet `mtu=1500` vs `1400`. `check_ospf_adjacency`?
- A. full_adjacency=True
- B. mismatches=['mtu']
- C. mismatches=['area']
- D. duplicate_router_id

**5.** `[L3]` Configure a floating static default backup via LTE `203.0.113.2` when OSPF (AD 110) provides the primary default route.
- A. ip route 0.0.0.0 0.0.0.0 203.0.113.2 1
- B. ip route 0.0.0.0 0.0.0.0 203.0.113.2 150
- C. router ospf 1 -> ad 150
- D. default-information originate 1

**6.** `[L4]` Why do routers `R3` and `R4` stay legitimately in state `2WAY/DROTHER` on a 4-router shared Ethernet segment?
- A. Both are DROTHERs syncing only via DR/BDR to stop O(N^2) flooding
- B. OSPF is broken
- C. MTU mismatch
- D. Duplicate Router-ID

**7. Transfer Prompt:** Summarize one real failure prevented by your verified Unit Lab test suite.
