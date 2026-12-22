# Unit 12 Summative 50-Question Mastery Exam (Zero Spoilers)

50 comprehensive items (`10 L1`, `10 L2`, `10 L3`, `10 L4`, `10 L5`). Teacher key is stored separately in [unit-test-50-answer-key.md](./unit-test-50-answer-key.md).

---

**1.** `[L1 · CCNA]` In what order does a router process statements inside an Access Control List?

- **A.** Alphabetical
- **B.** Bottom-up
- **C.** Top-down, stopping at first match
- **D.** Highest port number first

**2.** `[L1 · CCNA]` Which ACL type filters traffic exclusively by Source IPv4 address (`1–99`)?

- **A.** Reflexive ACL
- **B.** MAC ACL
- **C.** Extended ACL
- **D.** Standard ACL

**3.** `[L1 · CCNA]` Where do best practices place Extended IPv4 ACLs (`100–199`)?

- **A.** Closest to the destination
- **B.** Inside DHCP
- **C.** Closest to the source
- **D.** Only on switches

**4.** `[L1 · CCNA]` What does `PAT` stand for in Cisco NAT Overload?

- **A.** Protocol Auth Token
- **B.** Packet Access Tunnel
- **C.** Port Address Translation
- **D.** Primary Address Table

**5.** `[L1 · CompTIA-Sec+]` Which IPsec protocol encrypts packet payloads for confidentiality?

- **A.** GRE (47)
- **B.** ESP (50)
- **C.** AH (51)
- **D.** ICMP (1)

**6.** `[L1 · CCNA]` Which UDP port handles standard IKE key exchange (prior to NAT-T)?

- **A.** 161
- **B.** 500
- **C.** 22
- **D.** 123

**7.** `[L1 · CompTIA-Sec+]` Which SNMP version adds user-based SHA authentication and AES encryption (`authPriv`)?

- **A.** SNMPv1
- **B.** SNMPv3
- **C.** SNMPv2c
- **D.** Syslog

**8.** `[L1 · CCNA]` What Syslog severity number represents Debug messages (lowest urgency)?

- **A.** 0
- **B.** 3
- **C.** 7
- **D.** 5

**9.** `[L1 · CCNA]` Which QoS DSCP class prioritizes interactive real-time voice (`VoIP`) frames?

- **A.** Best Effort (0)
- **B.** Null0
- **C.** Expedited Forwarding (EF 46)
- **D.** CS1 Scavenger

**10.** `[L1 · CCNA]` What two planes does Software-Defined Networking (`SDN`) separate?

- **A.** VLAN and STP
- **B.** Layer 1 and Layer 2
- **C.** Control Plane and Data Plane
- **D.** RAM and CPU

**11.** `[L2 · CCNA]` Why put specific `deny` entries ABOVE broader `permit` entries in an ACL?

- **A.** Syntax error
- **B.** Permit always overrides
- **C.** First-match halts at broader permit making lower denies dead code
- **D.** Deny rules use more CPU

**12.** `[L2 · CompTIA-Sec+]` Contrast `Stateless Router ACLs` vs `Stateful Next-Gen Firewalls (NGFW)`.

- **A.** NGFW ignores IPs
- **B.** Stateless inspects single packets; Stateful tracks active connections
- **C.** Identical hardware
- **D.** Stateless drops HTTPS

**13.** `[L2 · CompTIA-Sec+]` Why isolate public Web/Mail servers inside a `DMZ` network segment?

- **A.** Eliminates HTTPS
- **B.** Removes DNS
- **C.** Makes Wi-Fi faster
- **D.** Isolates public servers from direct L2/L3 paths into internal DBs

**14.** `[L2 · CCNA]` Distinguish `Inside Local`, `Inside Global`, `Outside Local`, and `Outside Global` in NAT.

- **A.** Inside Global stays RFC1918
- **B.** NAT hides MACs only
- **C.** Inside Local = private IP; Inside Global = public IP; Outside = remote
- **D.** All four are identical

**15.** `[L2 · CCNA]` Why is PAT (`NAT Overload`) nearly universal across homes and enterprises?

- **A.** PAT stretches scarce IPv4 by multiplexing 1000s across 1 IP via ports
- **B.** Static NAT is banned
- **C.** PAT removes gateways
- **D.** PAT encrypts traffic

**16.** `[L2 · CCNA]` Compare `Site-to-Site IPsec VPN` vs `Remote-Access Client VPN`.

- **A.** Site-to-Site needs zero routers
- **B.** No difference
- **C.** Site-to-Site joins gateways; Remote-Access connects roving laptops
- **D.** Remote-Access uses AH only

**17.** `[L2 · CCNA]` Contrast `Traffic Policing` vs `Traffic Shaping` when enforcing WAN bandwidth caps.

- **A.** Identical
- **B.** Shaping drops packets blindly
- **C.** Policing drops spikes sharply; Shaping buffers/smooths bursts cleanly
- **D.** Policing queues indefinitely

**18.** `[L2 · CompTIA-Sec+]` Why synchronize ALL routers, switches, firewalls, and servers via authenticated **NTP**?

- **A.** NTP updates IOS
- **B.** Unaligned device clocks break multi-host SIEM attack timelines
- **C.** NTP speeds OSPF
- **D.** Fixes bad cables

**19.** `[L2 · CCNA]` Explain why `Spine-Leaf` topology became standard in modern cloud/AI data centers.

- **A.** Replaces optical fiber
- **B.** Eliminates IPs
- **C.** Uses fewer cables always
- **D.** Equal 2-hop paths between any leaf racks prevent tree bottlenecks

**20.** `[L2 · CCNA]` How do `Ansible`, `Terraform`, and REST APIs prevent configuration drift across 100 switches?

- **A.** Forces manual SSH typing
- **B.** Reboots switches daily
- **C.** Idempotent declarative configs keep all switches identically compliant
- **D.** Disables ACLs

**21.** `[L3 · CCNA]` Which Extended ACL line permits TCP HTTPS (`443`) from anywhere ONLY to Web Server `10.60.1.10`?

- **A.** permit 443 all
- **B.** access-list 110 deny ip any any
- **C.** access-list 10 permit 10.60.1.10
- **D.** access-list 110 permit tcp any host 10.60.1.10 eq 443

**22.** `[L3 · CCNA]` Which IOS commands configure PAT Overload on pool `NAT_ACL` using WAN interface `Gi0/1`?

- **A.** snmp-server v3
- **B.** ip route 0.0.0.0
- **C.** ip nat inside source list NAT_ACL interface Gi0/1 overload
- **D.** ip nat static 192.168.1.1

**23.** `[L3 · CCNA]` What does `evaluate_acl` return for `UDP -> 10.0.0.1:53` when ACL only permits `TCP -> :443`?

- **A.** {'action': 'DENY', 'matched_rule_index': -1}
- **B.** SyntaxError
- **C.** PERMIT 0
- **D.** Matches TCP

**24.** `[L3 · CompTIA-Sec+]` Rules: 0=`PERMIT TCP ANY->ANY:80`, 1=`DENY TCP ANY->ANY:80`. Which index is flagged shadowed?

- **A.** `[]`
- **B.** `[-1]`
- **C.** `[1]`
- **D.** `[0]`

**25.** `[L3 · CCNA]` What does `translate_nat_pat('10.0.1.5', 4000, '198.51.100.1', tbl)` guarantee if called TWICE with same args?

- **A.** Allocates 2 ports
- **B.** Returns 10.0.1.5
- **C.** Raises error
- **D.** Reuses the same `198.51.100.1:port` mapping cleanly without duplicates

**26.** `[L3 · CompTIA-Sec+]` Which IOS command turns on secure SNMPv3 authenticated + encrypted polling?

- **A.** snmp-server group SEC v3 priv + user auth sha + priv aes 128
- **B.** snmp-server v1
- **C.** no snmp enable
- **D.** snmp-server community public RO

**27.** `[L3 · CCNA]` Which command enables Syslog logging to remote SIEM `10.90.0.50` at minimum severity `warnings (4)`?

- **A.** debug ip packet
- **B.** no service timestamps
- **C.** logging host 10.90.0.50; logging trap warnings
- **D.** logging off

**28.** `[L3 · Shell-Bash]` Why does `audit_snmp_config` in `lab.sh` assert `grep -q 'authPriv'`?

- **A.** Tests Wi-Fi channel
- **B.** Checks MTU
- **C.** Asserts mandatory SHA auth + AES encrypted SNMPv3 mode cleanly
- **D.** Checks Telnet banner

**29.** `[L3 · CCNA]` Which HTTP status code from a REST SDN controller indicates a newly created VLAN object succeeded cleanly?

- **A.** 500 Server Error
- **B.** 201 Created (or 200 OK)
- **C.** 403 Forbidden
- **D.** 404 Not Found

**30.** `[L3 · CCNA]` Which Cisco CLI command inspects live inside/outside NAT translations?

- **A.** show ip nat translations
- **B.** show vlan brief
- **C.** show spanning-tree
- **D.** show ip ospf neighbor

**31.** `[L4 · CCNA]` You apply ACL `105` inbound on `Gi0/0`, permitting HTTP `80/443`, and suddenly ALL DNS lookups stop working! Cause?

- **A.** Forgot `permit udp any any eq 53` before implicit deny dropped DNS!
- **B.** NTP skewed
- **C.** Switch lacked PortFast
- **D.** PAT blocked HTTP

**32.** `[L4 · CCNA]` `show ip nat statistics` shows 0 hits even with a PAT rule defined! Most common oversight?

- **A.** Trunk pruned
- **B.** SNMP blocked NAT
- **C.** QoS slowed packets
- **D.** Missing `ip nat inside`/`outside` tags or mismatched NAT source ACL

**33.** `[L4 · CompTIA-Sec+]` Why avoid ACL `permit tcp any 10.0.0.0/8 eq 22` even when servers enforce SSH keys?

- **A.** Port 22 disables TLS
- **B.** ACLs slow Gigabit links
- **C.** Internal switches drop SSH
- **D.** Exposes internal SSH directly globally; gate via VPN/jump-bastion IPs

**34.** `[L4 · CCNA]` During a site-to-site IPsec debug, `Phase 1` completes (`QM_IDLE`), yet `Phase 2` fails immediately. Most common cause?

- **A.** Broken fiber light
- **B.** Wrong SNMP string
- **C.** Asymmetric Phase 2 crypto ACLs mismatch between HQ and Branch peers
- **D.** Clock off by 1ms

**35.** `[L4 · Roadmap-Cyber]` Why do incident responders prefer `NetFlow + Syslog` over storing full PCAPs for 365 days?

- **A.** Full 10Gbps PCAP breaks storage; flow/log telemetry retains core truth
- **B.** PCAPs hold zero IP data
- **C.** Syslog encrypts AES
- **D.** NetFlow replaces firewalls

**36.** `[L4 · CCNA]` What risk triggers if an SDN script calls REST `PUT` with 1 ACL rule instead of `PATCH`?

- **A.** `PUT` overwrites entire ACL (wiping rules); `PATCH` edits safely!
- **B.** Both identical
- **C.** PUT ignores ACLs
- **D.** PATCH deletes controller

**37.** `[L4 · CompTIA-Sec+]` Why can an attacker monitoring unencrypted `SNMPv2c` read/write traffic compromise a network in 30 seconds?

- **A.** v2c disables OSPF
- **B.** SNMP encrypts passwords
- **C.** UDP 161 blocks firewalls
- **D.** Sniffing cleartext `private` lets attackers overwrite router configs!

**38.** `[L4 · CCNA]` A company configures `debug ip packet` remotely over SSH on a loaded core router and locks up the whole chassis! Why?

- **A.** SSH uses too much RAM
- **B.** ACL 100 failed
- **C.** PAT looped
- **D.** Unfiltered `debug` swamps CPU interrupts dropping OSPF and SSH links

**39.** `[L4 · CompTIA-Sec+]` Why must inbound internet ACLs ALWAYS drop packets claiming your own internal RFC1918 source IP (`spoofed ingress`)?

- **A.** RFC1918 breaks HTTP
- **B.** Stops DHCPv4
- **C.** Router drops local LAN
- **D.** External packets spoofing internal RFC1918 source IPs fail BCP 38

**40.** `[L4 · CCNA]` Why does binding static 1:1 DMZ NAT `.50` without `overload` break outbound workstation browsing?

- **A.** Dedicated 1:1 static NAT locks `.50` solely to DMZ; outbound needs PAT
- **B.** SNMP blocked IP
- **C.** VLAN 60 dropped
- **D.** DMZ lacks DNS

**41.** `[L5 · CCNA]` Architect the complete enterprise perimeter covering LANs, DMZ, branch VPN & telemetry.

- **A.** NGFW + BCP38/ACLs + DMZ + PAT + IKEv2/ESP VPN + SNMPv3 + Syslog + NTP
- **B.** Disable NAT and ACLs
- **C.** Use Telnet + SNMP public + AH-only VPN
- **D.** Connect internal switches straight to ISP modem with permit any

**42.** `[L5 · CCNA]` Why is automated `detect_shadowed_acl_rules` validation crucial before deploying firewall rule edits across 50 sites?

- **A.** Stops dead-code emergency blocks placed below broad permits pre-push
- **B.** Speeds OSPF Hellos
- **C.** Encrypts packets
- **D.** Fixes Wi-Fi channels

**43.** `[L5 · CCNA]` Compare traditional `Cisco IOS CLI SSH automation` vs modern `NETCONF/RESTCONF JSON/YANG APIs`.

- **A.** Structured JSON/YANG schemas eliminate fragile CLI screen-scraping
- **B.** CLI text never changes
- **C.** REST disables HTTPS
- **D.** Identical reliability

**44.** `[L5 · CCNA]` Evaluate replacing legacy leased T1 WAN lines with Encrypted `SD-WAN (IPsec over dual Broadband + 5G)`.

- **A.** T1 runs faster
- **B.** Broadband has zero privacy
- **C.** SD-WAN removes ACLs
- **D.** Cuts leased-line cost scaling bandwidth via encrypted IKEv2 overlays

**45.** `[L5 · CompTIA-Sec+]` How safely handle legacy sensors limited to SNMPv2c while locking down enterprise telemetry?

- **A.** Enable Telnet
- **B.** Isolate legacy gear in OOB Mgmt VLAN with RO ACL strictly to poller
- **C.** Throw out building HVAC
- **D.** Leave private RW on public Wi-Fi

**46.** `[L5 · CompTIA-Sec+]` Why does `evaluate_acl` return `{action, matched_rule_index}` rather than just a boolean `True/False`?

- **A.** Booleans are invalid
- **B.** Uses more CPU
- **C.** Surfaces the exact winning rule index enabling fast ACL audit proofs!
- **D.** Hides implicit deny

**47.** `[L5 · CompTIA-Sec+]` Why avoid letting 50 internal core switches query external `pool.ntp.org` directly?

- **A.** Saves 1 switch port
- **B.** Faster clock sync
- **C.** Avoids UTC
- **D.** Expose only 2 hardened internal NTP masters externally; feed LAN in!

**48.** `[L5 · CCNA]` How do DMZ segmentation, stateful firewalling & QoS shield VoIP during traffic floods?

- **A.** DMZ stops cables breaking
- **B.** Edge rate-limits drop floods early while QoS shields VoIP EF queues
- **C.** No interaction exists
- **D.** QoS stops SQL injection

**49.** `[L5 · Roadmap-Cyber]` Why manage ACLs, NAT, OSPF, and SDN JSON payloads via Git-tracked CI/CD pipelines?

- **A.** Slower incident response
- **B.** Adds peer review, automated ACL shadow tests, rollback & audit logs
- **C.** Replaces firewalls
- **D.** Removes TCP/IP

**50.** `[L5 · CCNA]` Synthesize Units 09–12 (`Volume 3`) into a coherent enterprise network engineering workflow.

- **A.** Harden L2 edge, converge L3 OSPF core & guard/automate perimeter
- **B.** Disable L2 completely
- **C.** Each layer works identically alone
- **D.** Only passwords matter
