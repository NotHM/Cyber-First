# Unit 09 Post-Unit Summative Evaluation (Zero Spoilers)

> **Purpose:** Measure mastery after completing all 5 lessons, Bash/Python TDD labs, and Demo Day.

**1.** `[L3]` Two switches connect over `Gi0/1` with `channel-group 1 mode passive` on BOTH ends. Outcome?
- A. LACP forms at 2Gbps
- B. Bundle stays down because neither switch sends LACP PDUs
- C. STP turns off
- D. VLAN 10 deletes

**2.** `[L3]` SW1 (prio 4096, MAC `00aa...`) vs SW2 (prio 24576, MAC `0000...`). `elect_stp_root_bridge` picks?
- A. SW2 (lowest MAC)
- B. SW1 (lowest priority 4096)
- C. Tie broken by IP
- D. ValueError

**3.** `[L3]` `audit_trunk_native_vlans` on SW-A `{native:99, [10,20,99]}` vs SW-B `{native:1, [10,20,99]}` gives?
- A. healthy=True
- B. healthy=False, native_match=False
- C. vlan_mismatch_a=[99]
- D. SyntaxError

**4.** `[L3]` Which subinterface command assigns VLAN 20 and native trunk behavior properly on a Cisco router?
- A. encapsulation dot1q 20
- B. encapsulation dot1q 20 native
- C. switchport access vlan 20
- D. ip helper-address

**5.** `[L4]` ROAS subinterfaces stay down despite clean subinterface configs; parent `Gi0/0` is admin down. Fix?
- A. Replace switch
- B. Run `no shutdown` on parent physical interface `Gi0/0`
- C. Lower STP cost
- D. Add static MAC

**6.** `[L3]` Check `{1000,full,[10,20],passive}` + `{1000,full,[10,20],passive}` in `check_etherchannel_compatibility`.
- A. bundle_up=True
- B. BOTH_PASSIVE_NO_NEGOTIATION
- C. SPEED_MISMATCH
- D. STATIC_ON_LACP_CONFLICT

**7. Transfer Prompt:** Summarize one real failure prevented by your verified Unit Lab test suite.
