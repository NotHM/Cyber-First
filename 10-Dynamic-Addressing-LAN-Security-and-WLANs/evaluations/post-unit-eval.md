# Unit 10 Post-Unit Summative Evaluation (Zero Spoilers)

> **Purpose:** Measure mastery after completing all 5 lessons, Bash/Python TDD labs, and Demo Day.

**1.** `[L3]` Check `audit_switch_port_hardening` on access port `Fa0/1` with `dhcp_trusted=True`.
- A. Compliant access port
- B. Flagged as noncompliant because access port has `dhcp_trusted=True`
- C. Err-disabled by HSRP
- D. Ignores uplinks

**2.** `[L3]` `detect_wireless_threats` sees `CorpWiFi` from BSSID `DE:AD:BE:00:00:01` (`trusted=['AA:BB:CC']`). Output?
- A. Clean AP
- B. Flags `EVIL_TWIN:DE:AD:BE:00:00:01`
- C. Flags WPA3
- D. Ignores SSID

**3.** `[L3]` Given R1 `{prio:100, ip:10.0.1.2}` and R2 `{prio:100, ip:10.0.1.9}`, what does `select_hsrp_active_router` return?
- A. R1
- B. R2 (highest IPv4 tiebreak)
- C. Load shared 50/50
- D. None

**4.** `[L4]` Clients in VLAN 20 pull `169.254.x.x` when central DHCP sits in VLAN 100. Why?
- A. Subnet mask wrong
- B. VLAN 20 gateway lacks `ip helper-address` so DHCP Discover drops
- C. Switches lack LACP
- D. PortFast broken

**5.** `[L4]` After swapping R1 priority from `100` to `150`, R2 (priority `110`) STILL stays Active HSRP gateway! Missing command?
- A. ip routing
- B. standby 1 preempt on R1
- C. no shutdown
- D. ip helper-address

**6.** `[L4]` You enable `ip arp inspection vlan 10`, and static-IP printer `10.10.0.50` goes dark. Fix?
- A. Disable DAI globally
- B. Create static ARP ACL for printer IP->MAC as `arp inspection filter`
- C. Set printer access port dhcp_trusted
- D. Reboot firewall

**7. Transfer Prompt:** Summarize one real failure prevented by your verified Unit Lab test suite.
