# Unit 10 Summative 50-Question Mastery Exam (Zero Spoilers)

50 comprehensive items (`10 L1`, `10 L2`, `10 L3`, `10 L4`, `10 L5`). Teacher key is stored separately in [unit-test-50-answer-key.md](./unit-test-50-answer-key.md).

---

**1.** `[L1 · CCNA]` Which UDP ports carry DHCPv4 server and client traffic?

- **A.** 20 and 21
- **B.** 53 and 80
- **C.** 5246 and 5247
- **D.** 67 and 68

**2.** `[L1 · CompTIA-A+]` What Windows/macOS link-local fallback range (`169.254.0.0/16`) indicates DHCP failed?

- **A.** Loopback
- **B.** RFC 1918
- **C.** CGNAT
- **D.** APIPA

**3.** `[L1 · CCNA]` What does `DORA` stand for in IPv4 DHCP?

- **A.** Dynamic Option Relay Address
- **B.** Discover Offer Request Acknowledge
- **C.** Drop Open Route Allow
- **D.** Domain Origin Record Auth

**4.** `[L1 · CCNA]` Which protocol uses Virtual IP + Virtual MAC `0000.0c07.acXX` for Cisco gateway redundancy?

- **A.** DTP
- **B.** LACP
- **C.** HSRP
- **D.** OSPF

**5.** `[L1 · CCNA]` Which defense limits the count of MAC addresses learned per switch access interface?

- **A.** NAT
- **B.** Port Security
- **C.** CDP
- **D.** DHCP Snooping

**6.** `[L1 · CCNA]` What database records legitimate IP-to-MAC-to-Port bindings learned by DHCP Snooping?

- **A.** CAM table
- **B.** CRL cache
- **C.** SPF LSDB
- **D.** DHCP Snooping binding database

**7.** `[L1 · CompTIA-Sec+]` Which wireless standard mandates Simultaneous Authentication of Equals (`SAE`) and PMF (`802.11w`)?

- **A.** WEP
- **B.** WPA2
- **C.** WPA3
- **D.** WPA

**8.** `[L1 · CCNA]` Which protocol tunnels AP-to-WLC traffic in Cisco split-MAC wireless designs?

- **A.** SMTP
- **B.** RADIUS
- **C.** CAPWAP
- **D.** SSH

**9.** `[L1 · CCNA]` Which 2.4 GHz channels do NOT overlap each other?

- **A.** 1, 4, 8
- **B.** 3, 6, 9
- **C.** 2, 5, 9
- **D.** 1, 6, 11

**10.** `[L1 · EC-Council-EHE]` What term describes a rogue AP mimicking a real corporate SSID to capture client credentials?

- **A.** Evil Twin
- **B.** Floating Route
- **C.** Root Bridge
- **D.** EtherChannel

**11.** `[L2 · CCNA]` Why configure `ip helper-address` on VLAN gateways in enterprise networks?

- **A.** Forces static IPs
- **B.** Replaces DNS servers
- **C.** Lets one central redundant DHCP cluster serve dozens of VLANs
- **D.** Stops broadcast storms

**12.** `[L2 · CCNA]` Compare `SLAAC` (`A=1, O=0, M=0`) vs `Stateful DHCPv6` (`A=0, O=0, M=1`).

- **A.** SLAAC uses IPv4 only
- **B.** Stateful never assigns IPs
- **C.** SLAAC self-builds IPv6 via RA; Stateful tracks full DHCPv6 leases
- **D.** Identical

**13.** `[L2 · CCNA]` How does `HSRP` failover stay invisible to connected Windows/macOS endpoints?

- **A.** DHCP re-leases every second
- **B.** Switches drop CAM tables
- **C.** Every PC runs BGP
- **D.** Standby assumes identical Virtual IP/MAC without changing PC gateways

**14.** `[L2 · CompTIA-Sec+]` Why is a CAM table overflow attack a confidentiality threat, not just availability?

- **A.** Full CAM table fails open, flooding frames out all ports to sniffers!
- **B.** Breaks TLS certs
- **C.** CAM tables hold passwords
- **D.** Forces HSRP Active flip

**15.** `[L2 · CCNA]` Explain why DHCP Snooping leaves 24 user jacks UNTRUSTED while trusting only the core router uplink.

- **A.** Drops malicious DHCP Offers on access jacks while permitting server
- **B.** Blocks all IPv4
- **C.** Drops HTTP
- **D.** Disables PoE

**16.** `[L2 · CompTIA-Sec+]` How does `Dynamic ARP Inspection (DAI)` neutralize ARP Cache Poisoning MITM attacks?

- **A.** Checks ARP IP/MAC claims against DHCP Snooping bindings cleanly
- **B.** Converts LAN to Wi-Fi
- **C.** Encrypts Ethernet II
- **D.** Disables ARP completely

**17.** `[L2 · CompTIA-Sec+]` Contrast `Personal (PSK/SAE)` vs `Enterprise (802.1X/RADIUS)` wireless authentication.

- **A.** Enterprise disables encryption
- **B.** Identical security
- **C.** Personal shares 1 password; Enterprise verifies unique user/RADIUS certs
- **D.** Personal uses TACACS+

**18.** `[L2 · CCNA]` Why is `WPA3 PMF (802.11w)` critical even in busy public campuses?

- **A.** Compresses video
- **B.** Cryptographically protects deauth frames against Evil Twin Wi-Fi DoS
- **C.** Boosts transmit power to 5W
- **D.** Hides MAC

**19.** `[L2 · CCNA]` Explain why `Port Security` violation `restrict` is often favored over `shutdown` in public conference rooms.

- **A.** `restrict` drops spoofed MACs and logs without locking out conference PCs
- **B.** Identical
- **C.** `restrict` deletes switches
- **D.** `shutdown` forgets to drop

**20.** `[L2 · CCNA]` How do autonomous APs differ from controller-based (WLC/CAPWAP) APs?

- **A.** Autonomous supports WPA3 only
- **B.** No difference
- **C.** Autonomous configures per-AP; WLC pushes unified policies fleet-wide
- **D.** WLC runs without cables

**21.** `[L3 · CCNA]` Which IOS commands configure HSRP group 1 VIP `10.10.0.1` on R1 with priority 150 and immediate takeover?

- **A.** ip helper-address 10.10.0.1
- **B.** standby 1 ip 10.10.0.1; standby 1 priority 150; standby 1 preempt
- **C.** arp access-list 1
- **D.** switchport mode access

**22.** `[L3 · CCNA]` Which command excludes static server IPs `10.10.0.1–10.10.0.20` from Cisco IOS DHCPv4 leases?

- **A.** arp timeout 20
- **B.** ip dhcp excluded-address 10.10.0.1 10.10.0.20
- **C.** ip helper-address 10.10.0.20
- **D.** no ip dhcp pool

**23.** `[L3 · CCNA]` Which command configures Port Security on `Fa0/1` for max 2 MACs, sticky learning, and `restrict` violation?

- **A.** ip arp inspection trust
- **B.** channel-group 2
- **C.** switchport port-security; max 2; mac-address sticky; violation restrict
- **D.** switchport mode dynamic

**24.** `[L3 · CCNA]` Which command enables Dynamic ARP Inspection on VLANs 10 and 20 globally?

- **A.** spanning-tree bpduguard
- **B.** standby 10 preempt
- **C.** ip dhcp snooping
- **D.** ip arp inspection vlan 10,20

**25.** `[L3 · CCNA]` `detect_wireless_threats` checks `{SecLab, 00:11:22:AA:BB:CC, WPA3-SAE}` with trusted OUI `00:11:22`. Result?

- **A.** EVIL_TWIN
- **B.** WEAK_WLAN_SEC
- **C.** SyntaxError
- **D.** Empty list `[]` (compliant AP)

**26.** `[L3 · CCNA]` What does `audit_switch_port_hardening` return when `Fa0/3` has `role='access'` and `bpdu_guard=False`?

- **A.** True
- **B.** {'noncompliant_access_ports': ['Fa0/3']}
- **C.** Empty list
- **D.** Includes Gi0/1 uplink

**27.** `[L3 · CCNA]` Which command stops DHCP Starvation floods on untrusted access interface `Fa0/10`?

- **A.** ip dhcp snooping limit rate 15
- **B.** ip helper-address
- **C.** duplex half
- **D.** ipv6 nd raguard

**28.** `[L3 · CCNA]` Which IPv6 switch feature stops rogue laptops from sending forged IPv6 Router Advertisements?

- **A.** CDP
- **B.** DTP
- **C.** RA Guard (`ipv6 nd raguard`)
- **D.** HSRP

**29.** `[L3 · CCNA]` In `select_hsrp_active_router`, R1 has `(prio 120, 10.0.1.2)` vs R2 `(prio 150, 10.0.1.1)`. Winner?

- **A.** R1 (higher IP)
- **B.** Tie
- **C.** Error
- **D.** R2 (priority 150 beats 120)

**30.** `[L3 · CompTIA-Sec+]` Which RADIUS TCP/UDP role operates when authenticating 802.1X wireless clients?

- **A.** Switch broadcasts passwords
- **B.** AP acts as Authenticator relaying EAP/RADIUS (UDP 1812) to server
- **C.** WLC runs OSPF
- **D.** Laptop talks directly to firewall via Telnet

**31.** `[L4 · CompTIA-Sec+]` PCs pull valid DHCP IP `.45`, yet Default Gateway reads `.250` instead of Router `.1`. Cause?

- **A.** Broken fiber core
- **B.** MTU mismatch
- **C.** PortFast enabled
- **D.** Rogue DHCP server answering on an untrusted port (Snooping off)

**32.** `[L4 · CCNA]` After enabling `ip dhcp snooping vlan 10`, NO client receives an IP address! Cause?

- **A.** Uplink trunk to DHCP server lacks `ip dhcp snooping trust`
- **B.** WPA3 blocked LAN
- **C.** VLAN 1 deleted
- **D.** Port Security blocks DNS

**33.** `[L4 · CCNA]` Users on two neighboring APs both set to Channel 6 suffer constant packet retries in a 2.4 GHz hallway. Fix?

- **A.** Set all APs to Channel 6
- **B.** Assign neighboring 2.4 GHz APs to non-overlapping Channels 1, 6, 11
- **C.** Increase transmit power 500%
- **D.** Downgrade to WEP

**34.** `[L4 · CompTIA-Sec+]` Why does `detect_wireless_threats` flag `WEAK_WLAN_SEC` on an official corporate OUI AP?

- **A.** Too many channels
- **B.** SSID has spaces
- **C.** HSRP mismatched
- **D.** Official AP misconfigured with `OPEN`, `WEP`, or `wps_enabled=True`!

**35.** `[L4 · EC-Council-EHE]` How does `arpspoof` on an unprotected switch let an attacker sniff victim-to-gateway traffic?

- **A.** Switch duplicates VLANs
- **B.** Forged ARP updates redirect PC & router MAC tables via attacker NIC
- **C.** TLS cracks automatically
- **D.** DNS deletes gateway

**36.** `[L4 · CompTIA-Sec+]` Someone plugs an unauthorized travel router into `Fa0/12`. Which controls block it cleanly?

- **A.** Enable Telnet
- **B.** Turn off RSTP
- **C.** Port Security (802.1X or MAC lock) + BPDU Guard + DHCP Snooping untrusted
- **D.** Disable syslog

**37.** `[L4 · CCNA]` Why do iOS/Android MAC randomization features interact with `sticky` switch Port Security / open Wi-Fi portals?

- **A.** DHCP bans random MACs
- **B.** Switches cannot read random hex
- **C.** MAC randomization breaks TCP/IP
- **D.** Random MACs shift on re-enroll; 802.1X identity certs avoid MAC breaks

**38.** `[L4 · CCNA]` A client receives an IPv6 link-local `fe80::...` address ONLY, never a global `2001:db8:...` address. Check router!

- **A.** WPA2 missing
- **B.** Missing NAT
- **C.** Missing `ipv6 unicast-routing` or suppressed Router Advertisements
- **D.** Switch lacks DAI

**39.** `[L4 · CCNA]` Why does setting HSRP `track` on the WAN uplink interface prevent blackholing when the ISP fiber cuts on Active R1?

- **A.** Track runs LACP
- **B.** Track resets passwords
- **C.** Track doubles LAN speed
- **D.** Interface track lowers priority on WAN cut so R2 preempts fast!

**40.** `[L4 · EC-Council-EHE]` Rogue Evil Twin blasts high-power Open corporate SSID in the lobby. Best defense?

- **A.** Allow auto-connect Open Wi-Fi
- **B.** Turn off firewall
- **C.** Use WEP keys
- **D.** WLC/WIPS containment + WPA3-Enterprise MDM locking out Open fallback

**41.** `[L5 · CCNA]` Design the complete security architecture for a 300-seat enterprise branch switch + wireless deployment.

- **A.** Open ports + shared PSK `Welcome1`
- **B.** 802.1X+PortSec, Snooping (uplink), DAI, RA Guard, HSRP Track, WPA3/PMF
- **C.** WPA2-TKIP + WPS
- **D.** Single gateway + no DAI

**42.** `[L5 · CCNA]` Why does `audit_switch_port_hardening` apply stricter checks to `access` than `uplink` ports?

- **A.** Uplinks run at 10Mbps
- **B.** Uplinks carry VLAN 1 only
- **C.** Access ports never carry traffic
- **D.** Max-1 MAC or untrusted DHCP on uplinks would break all downstream LANs!

**43.** `[L5 · CompTIA-Sec+]` Compare `WPA3-SAE` vs `802.1X EAP-TLS` for a 5,000-device corporate campus vs. a 10-person home office.

- **A.** WPA3-SAE replaces certs everywhere
- **B.** Neither encrypts traffic
- **C.** Campuses need 802.1X cert revocation; small sites favor WPA3-SAE
- **D.** EAP-TLS is for coffee shops

**44.** `[L5 · CompTIA-Sec+]` Critique trusting a switch vendor's `MAC authentication bypass (MAB)` without pairing VLAN quarantine/DAI/ACLs.

- **A.** MACs clone easily from hardware labels; isolate legacy IoT via ACLs
- **B.** MAC addresses cannot be spoofed
- **C.** Printers run SSH
- **D.** MAB uses TLS 1.3

**45.** `[L5 · CCNA]` Evaluate disabling `HSRP preempt` vs enabling `preempt delay` after a flapping core link recovers.

- **A.** Reboot switches twice
- **B.** `preempt delay` lets OSPF/STP converge before reclaiming gateway!
- **C.** Disable HSRP completely
- **D.** Never wait before preempt

**46.** `[L5 · Roadmap-Cyber]` How does `unit-10` wireless verification detect silent security regression from a single AP config drift?

- **A.** Relies on annual pentest only
- **B.** Checks signal bars only
- **C.** Continuous audits catch accidental WEP/WPS drift against trusted OUIs
- **D.** Blocks 5GHz

**47.** `[L5 · EC-Council-EHE]` Recommend mitigation when an employee reports their OS prompted 'New Wi-Fi Certificate Untrusted' on the corporate SSID.

- **A.** Disable RADIUS
- **B.** Tell user click Ignore
- **C.** Switch SSID to Open
- **D.** Warn user NEVER click Trust; triangulate & contain rogue BSSID via WLC

**48.** `[L5 · CCNA]` Why pair IPv6 `RA Guard` alongside IPv4 `DHCP Snooping + DAI` on every dual-stack LAN?

- **A.** IPv4-only DAI leaves IPv6 open to forged Router Advertisement MITM!
- **B.** RA Guard runs on WAN only
- **C.** DHCP Snooping handles IPv6
- **D.** IPv6 already prevents spoofing

**49.** `[L5 · CompTIA-Sec+]` Why isolate VoIP phones, Guest tablets, and Admin laptops onto separate VLANs/SSIDs?

- **A.** Increases Wi-Fi speed
- **B.** Eliminates IP addresses
- **C.** Each device tier carries unique trust boundaries and firewall ACL rules
- **D.** Reduces switch port count

**50.** `[L5 · CCNA]` Synthesize how Unit 09 L2 Trunks + Unit 10 DAI/DHCP Snooping/WPA3 defend the entire enterprise edge.

- **A.** Access-edge controls verify MAC/IP identity before packets enter L3 core
- **B.** Only prevents hardware dust
- **C.** Disables internet
- **D.** Replaces L3 firewalls
