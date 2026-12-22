# Unit 09 Summative 50-Question Mastery Exam (Zero Spoilers)

50 comprehensive items (`10 L1`, `10 L2`, `10 L3`, `10 L4`, `10 L5`). Teacher key is stored separately in [unit-test-50-answer-key.md](./unit-test-50-answer-key.md).

---

**1.** `[L1 · CCNA]` What IEEE standard defines VLAN trunk frame tagging?

- **A.** 802.15.4
- **B.** 802.11ax
- **C.** 802.1X
- **D.** 802.1Q

**2.** `[L1 · CCNA]` How many bits make up the VLAN ID (VID) field in an 802.1Q header?

- **A.** 32 bits
- **B.** 8 bits
- **C.** 16 bits
- **D.** 12 bits

**3.** `[L1 · CCNA]` What table does an Ethernet switch consult to forward frames to a known unicast host?

- **A.** Firewall NAT pool
- **B.** CAM / MAC address table
- **C.** Routing table
- **D.** ARP proxy cache

**4.** `[L1 · CCNA]` Which STP priority value is the standard Cisco lowest non-zero Root recommendation?

- **A.** 0 or 4096
- **B.** 61440
- **C.** 65535
- **D.** 32768

**5.** `[L1 · CCNA]` Which protocol dynamically negotiates open-standard EtherChannel across vendors?

- **A.** LACP
- **B.** DTP
- **C.** VTP
- **D.** PAgP

**6.** `[L1 · CCNA]` What command creates VLAN 40 named `SOC_Monitors` in global configuration mode?

- **A.** trunk vlan 40
- **B.** interface vlan 40
- **C.** ip route vlan 40
- **D.** vlan 40 then name SOC_Monitors

**7.** `[L1 · CCNA]` Which STP port state forwards user data frames normally?

- **A.** Blocking
- **B.** Forwarding
- **C.** Learning
- **D.** Listening

**8.** `[L1 · CCNA]` What Cisco protocol sends negotiation messages to form trunks automatically if not disabled?

- **A.** OSPF
- **B.** BGP
- **C.** DTP
- **D.** ICMP

**9.** `[L1 · CCNA]` Which command converts a physical Catalyst switch port into a routed Layer 3 port?

- **A.** no switchport
- **B.** switchport nonegotiate
- **C.** spanning-tree guard root
- **D.** duplex full

**10.** `[L1 · CCNA]` How many active physical links can one LACP EtherChannel actively bundle at once?

- **A.** 4
- **B.** 32
- **C.** 8
- **D.** 2

**11.** `[L2 · CompTIA-Sec+]` Why segment Finance, Guest Wi-Fi, and IoT Printers into separate VLANs?

- **A.** Doubles internet ISP bandwidth
- **B.** Shrinks broadcast domains and isolates sensitive traffic at Layer 2
- **C.** Deletes IPv4 headers
- **D.** Bypasses router ACLs

**12.** `[L2 · CCNA]` Contrast `switchport mode access` vs `switchport mode trunk`.

- **A.** Trunk drops all tags
- **B.** Access carries 4094 VLANs
- **C.** Access carries 1 untagged VLAN; trunk carries multiple tagged VLANs
- **D.** Identical modes

**13.** `[L2 · CCNA]` Why do all switches share only ONE STP Root Bridge per spanning-tree instance?

- **A.** Allows broadcast storms
- **B.** Replaces DNS
- **C.** Creates a single loop-free tree root for path cost calculation
- **D.** Disables CAM tables

**14.** `[L2 · CCNA]` How do Rapid PVST+ (`802.1w`) and legacy STP (`802.1D`) differ in convergence speed?

- **A.** Legacy 802.1D is faster
- **B.** 802.1D blocks all VLANs
- **C.** RSTP runs without BPDUs
- **D.** RSTP Proposal/Agreement handshakes converge in <2s vs 30–50s timers

**15.** `[L2 · CCNA]` Why enable `spanning-tree portfast` on PC workstation access ports ONLY?

- **A.** Connects switch uplinks faster
- **B.** Skips 30s listen/learn wait so edge hosts pull DHCP fast without loops
- **C.** Hides MAC addresses
- **D.** Doubles EtherChannel speed

**16.** `[L2 · CompTIA-Sec+]` What does `spanning-tree bpduguard enable` guarantee on PortFast edge ports?

- **A.** Deletes Native VLAN
- **B.** Enables Telnet
- **C.** Places edge port in `err-disabled` if any rogue switch BPDU arrives
- **D.** Makes every laptop Root Bridge

**17.** `[L2 · CCNA]` Compare Router-on-a-Stick (`ROAS`) against Layer 3 Switch `SVI` routing.

- **A.** ROAS cannot route VLANs
- **B.** SVIs lack IP addresses
- **C.** Both use software-only CPUs
- **D.** ROAS hairpins over 1 trunk cable; L3 SVIs switch at ASIC hardware rate

**18.** `[L2 · CCNA]` Why do EtherChannel links stay UP in STP as a single logical `Port-channel`?

- **A.** EtherChannel disables MAC learning
- **B.** EtherChannel lowers MTU
- **C.** STP views the bundle as 1 logical link instead of blocking parallel
- **D.** STP ignores trunks

**19.** `[L2 · CompTIA-Sec+]` Explain why VLAN 1 poses both a management and trunking security risk.

- **A.** VLAN 1 carries control protocols and default native trunk traffic
- **B.** VLAN 1 only supports IPv6
- **C.** Switches ban VLAN 1 IPs
- **D.** VLAN 1 is slower

**20.** `[L2 · CCNA]` How does a Voice VLAN allow a PC and IP phone to share one wall drop cleanly?

- **A.** Uses Hub mode
- **B.** Both share Native VLAN 1
- **C.** Phone strips PC IPs
- **D.** Tags VoIP via LLDP-MED/CDP while keeping PC traffic untagged on Data

**21.** `[L3 · CCNA]` Which IOS commands configure `Fa0/1` as an untagged workstation port in VLAN 20 with PortFast & BPDU Guard?

- **A.** channel-group 1 mode on
- **B.** switchport mode trunk; no switchport
- **C.** ip address 10.0.0.1 255.0.0.0
- **D.** mode access; access vlan 20; portfast; spanning-tree bpduguard enable

**22.** `[L3 · CCNA]` Which command bundle forms a working LACP EtherChannel between SW1 and SW2?

- **A.** Both `mode passive`
- **B.** SW1 `mode on` + SW2 `mode active`
- **C.** Both `auto` PAgP vs `active` LACP
- **D.** SW1 `mode active` + SW2 `mode passive` (or both `active`)

**23.** `[L3 · CCNA]` Given `switches=[{SW1, prio=4096, mac=ff}, {SW2, prio=4096, mac=11}]`, who wins `elect_stp_root_bridge`?

- **A.** SW1
- **B.** Exception
- **C.** SW2 (`4096` tie broken by lower MAC `11`)
- **D.** Highest priority wins

**24.** `[L3 · CCNA]` Which command creates L3 SVI gateway `10.30.0.1/24` for VLAN 30 on a Catalyst L3 switch?

- **A.** interface vlan 30 -> ip address 10.30.0.1 255.255.255.0 -> no shutdown
- **B.** switchport voice vlan 30
- **C.** vlan 30 -> ip address
- **D.** int gi0/1.30 -> ip helper

**25.** `[L3 · Shell-Bash]` Which Bash filter inside `test_bash_sh` passes `check_trunk_native_match`?

- **A.** Both trunk config files have equal non-1 `native=<id>` values
- **B.** One file has `native=1`
- **C.** Files have `native=10` and `native=20`
- **D.** Missing `native=` key

**26.** `[L3 · CCNA]` Which command displays active trunk ports, native VLAN, and forwarding allowed VLANs on Cisco IOS?

- **A.** show version
- **B.** show clock
- **C.** show interfaces trunk
- **D.** show flash

**27.** `[L3 · CCNA]` Which command verifies EtherChannel bundle status (`SU` = Layer 2 In-Use, `P` = Bundled)?

- **A.** show ip ospf
- **B.** show etherchannel summary
- **C.** show mac address-table
- **D.** show arp

**28.** `[L3 · CCNA]` What does `audit_trunk_native_vlans({99, [10,20,99]}, {99, [10,99]})` flag in `vlan_mismatch_a`?

- **A.** `[99]`
- **B.** Empty list
- **C.** `[20]` present on Switch A but pruned on Switch B
- **D.** Native mismatch

**29.** `[L3 · CCNA]` Which command hardens a trunk interface `Gi0/24` so it NEVER participates in DTP negotiation?

- **A.** spanning-tree portfast
- **B.** mode trunk + switchport nonegotiate + trunk native vlan 99
- **C.** switchport mode dynamic desirable
- **D.** no ip routing

**30.** `[L3 · CCNA]` Which command configures primary root bridge automatically for VLANs 10 and 20 in IOS?

- **A.** spanning-tree mode disable
- **B.** ip route root
- **C.** vlan 10 primary
- **D.** spanning-tree vlan 10,20 root primary

**31.** `[L4 · CCNA]` VLAN 20 works across trunk `Gi0/1`, yet VLAN 30 drops completely across switches. Diagnose!

- **A.** VLAN 30 was pruned from `switchport trunk allowed vlan` on one switch side
- **B.** RAM full
- **C.** IPv6 missing
- **D.** STP blocked MAC

**32.** `[L4 · CCNA]` What does `check_etherchannel_compatibility` report when allowed VLANs mismatch (`[10,20]` vs `[10,20,30]`)?

- **A.** Succeeds at 2Gbps
- **B.** Fails speed
- **C.** Fails with `VLAN_MISMATCH`
- **D.** Enables passive

**33.** `[L4 · CCNA]` A workstation moves from port `Fa0/1` (VLAN 10) to `Fa0/2` (VLAN 20), and all network connectivity dies. Diagnose!

- **A.** CPU melted
- **B.** 802.1Q tag shrunk
- **C.** Fiber snapped
- **D.** `Fa0/2` uses wrong access VLAN or tripped BPDU/Port-Security lock

**34.** `[L4 · CCNA]` Why do spanning-tree `Root` switches sometimes unexpectedly shift when a brand-new switch boots in a wiring closet?

- **A.** EtherChannel lowers MAC
- **B.** Default priority 32768 + lower burned-in MAC beats an unpinned core!
- **C.** STP always picks newest switch
- **D.** DHCP overwrites BID

**35.** `[L4 · CCNA]` A switch reports high CPU utilization and continuous `MAC flapping` syslog alerts between `Gi0/1` and `Gi0/2`. Cause?

- **A.** Expired SSH key
- **B.** NTP drift
- **C.** DNS timeout
- **D.** Active L2 switching loop causing source MACs to flap between trunks

**36.** `[L4 · CCNA]` `interface vlan 50` shows `up/down` on a Layer 3 switch. Why is line protocol down?

- **A.** Zero active access or trunk switchports currently forward VLAN 50
- **B.** Missing LACP
- **C.** Wrong subnet mask
- **D.** PortFast active

**37.** `[L4 · CompTIA-Sec+]` Attacker on VLAN 99 sends `[outer 99][inner 10]`. Why does moving Native VLAN to 999 stop it?

- **A.** Routers drop VLAN 10
- **B.** PortFast blocks tags
- **C.** VLAN 999 encrypts headers
- **D.** VLAN 99 frames stay tagged across trunk since Native 999 won't strip 99

**38.** `[L4 · CCNA]` An EtherChannel shows `Gi0/1(P) Gi0/2(I)` (`I` = Stand-alone). What causes one port to stay standalone?

- **A.** Correct behavior
- **B.** Missing hostname
- **C.** VLAN/speed/duplex mismatch or partner cable lands on a separate switch
- **D.** Fast link speed

**39.** `[L4 · CCNA]` A switch running Router-on-a-Stick suddenly drops 50% throughput when VM backups cross between VLAN 10 and VLAN 20.

- **A.** Single 1Gbps ROAS trunk carries both IN and OUT traffic (hairpin)
- **B.** MAC table expired
- **C.** Native VLAN 99 slow
- **D.** STP blocked DNS

**40.** `[L4 · CCNA]` Why does enabling `PortFast` on an uplink trunk between two switches risk temporary broadcast storms?

- **A.** PortFast deletes VLAN 10
- **B.** PortFast blocks BPDUs
- **C.** PortFast forces 10Mbps
- **D.** PortFast forwards immediately before STP detects inter-switch loops

**41.** `[L5 · CCNA]` Design a resilient, loop-free campus distribution-to-access switch topology across two wiring closets.

- **A.** Route all east-west over 100Mbps ROAS
- **B.** Core 4096/8192, RSTP, LACP active, Native 999, nonegotiate, BPDU Guard
- **C.** Use Native VLAN 1 and PAgP auto everywhere
- **D.** Daisy-chain 8 hubs with STP off

**42.** `[L5 · CompTIA-Sec+]` Justify moving management SVIs off VLAN 1 into an isolated Out-of-Band Management VLAN with ACLs.

- **A.** Isolates admin SSH plane from user broadcasts and VLAN 1 probing
- **B.** Faster ping latency
- **C.** Disables CAM table
- **D.** Eliminates IP addresses

**43.** `[L5 · CCNA]` When designing an automated L2 switch compliance verifier, why check BOTH `native_match` AND `allowed_vlans` symmetry?

- **A.** Matching native VLAN still blackholes VLAN 20 if pruned on one end
- **B.** Replaces OSPF
- **C.** Only one VLAN can exist
- **D.** Speeds up CPU

**44.** `[L5 · CCNA]` Why switch EtherChannel hashing from `src-dst-mac` to `src-dst-ip` toward a core router?

- **A.** Loads stay 0%
- **B.** src-dst-ip breaks TCP
- **C.** src-dst-mac is always even
- **D.** `src-dst-mac` pins all router flows onto 1 cable; `src-dst-ip` spreads

**45.** `[L5 · CCNA]` Compare `Root Guard` vs `BPDU Guard` placement in a campus network.

- **A.** Identical behavior
- **B.** Both sit on Core loopback
- **C.** BPDU Guard protects host edge ports; Root Guard protects trunk uplinks
- **D.** Root Guard speeds Wi-Fi

**46.** `[L5 · Roadmap-Cyber]` Why automate `unit-09` Trunk + STP + LACP verification before switch deployment?

- **A.** Deletes configs
- **B.** Catches VLAN leaks, passive deadlocks & 32768 defaults pre-cutover
- **C.** Skips SSH
- **D.** Replaces fiber cables

**47.** `[L5 · CCNA]` Recommend how to remediate a production switch experiencing an active L2 switching loop when SSH lags.

- **A.** Reboot server UPS
- **B.** Lower MTU to 68
- **C.** Use OOB console, trace flapping ports, shut loop, deploy RSTP+BPDU Guard
- **D.** Enable DTP auto

**48.** `[L5 · CCNA]` Critique configuring `channel-group 1 mode on` hastily to save typing `active` across two switches.

- **A.** LACP drops tags
- **B.** Mode `on` halves speed
- **C.** Only works in IPv6
- **D.** Static `on` disables LACP health checks so miswired links blackhole

**49.** `[L5 · CCNA]` How does `elect_stp_root_bridge` model tie-breaking deterministically across vendors?

- **A.** Random hash
- **B.** Sorts by `(priority, normalized_mac)` strictly lowest-first cleanly
- **C.** Highest VLAN ID
- **D.** Alphabetical hostname

**50.** `[L5 · CCNA]` Synthesize how Unit 09 L2 segmentation protects Unit 10 DHCP/WLAN and Unit 12 Perimeter Firewalls.

- **A.** VLANs replace firewalls completely
- **B.** Firewalls replace switches
- **C.** Clean VLANs, non-1 Native trunks & BPDU Guard secure L2 pre-firewall
- **D.** STP encrypts HTTP
