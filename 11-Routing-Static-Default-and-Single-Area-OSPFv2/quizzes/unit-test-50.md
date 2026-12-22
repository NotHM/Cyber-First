# Unit 11 Summative 50-Question Mastery Exam (Zero Spoilers)

50 comprehensive items (`10 L1`, `10 L2`, `10 L3`, `10 L4`, `10 L5`). Teacher key is stored separately in [unit-test-50-answer-key.md](./unit-test-50-answer-key.md).

---

**1.** `[L1 · CCNA]` Which routing rule always executes FIRST during packet forwarding?

- **A.** Lowest Metric
- **B.** Lowest Router-ID
- **C.** Highest Bandwidth
- **D.** Longest Prefix Match

**2.** `[L1 · CCNA]` What is the Administrative Distance of a Directly Connected network?

- **A.** 0
- **B.** 1
- **C.** 90
- **D.** 110

**3.** `[L1 · CCNA]` What is the default Administrative Distance of a Static Route?

- **A.** 0
- **B.** 110
- **C.** 120
- **D.** 1

**4.** `[L1 · CCNA]` Which IPv4 prefix represents the default route (gateway of last resort)?

- **A.** 127.0.0.0/8
- **B.** 169.254.0.0/16
- **C.** 0.0.0.0/0
- **D.** 255.255.255.255/32

**5.** `[L1 · CCNA]` Which OSPF area ID must exist as the backbone area in Single-Area OSPFv2?

- **A.** Area 0
- **B.** Area 255
- **C.** Area 1
- **D.** Area 10

**6.** `[L1 · CCNA]` Which data structure stores every router's advertised topology state inside an OSPF area?

- **A.** CAM Table
- **B.** Link-State Database (LSDB)
- **C.** ARP Cache
- **D.** DHCP Pool

**7.** `[L1 · CCNA]` What algorithm converts the OSPF LSDB into loop-free best paths?

- **A.** Bellman-Ford
- **B.** Dijkstra SPF
- **C.** AES-GCM
- **D.** SHA-256

**8.** `[L1 · CCNA]` Which wildcard mask matches a single exact IPv4 host (`ip ospf` / ACL host)?

- **A.** 255.255.255.255
- **B.** 0.0.0.255
- **C.** 255.0.0.0
- **D.** 0.0.0.0

**9.** `[L1 · CCNA]` Which Cisco IOS command configures a deterministic 32-bit OSPF Router-ID?

- **A.** hostname 1.1.1.1
- **B.** standby 1 id
- **C.** router-id 1.1.1.1 (under router ospf)
- **D.** ip router-id

**10.** `[L1 · CCNA]` What is the default OSPF Dead interval on standard broadcast Ethernet?

- **A.** 120s
- **B.** 10s
- **C.** 20s
- **D.** 40s

**11.** `[L2 · CCNA]` Why do routers prefer `/26` over `/16` even when `/16` has lower Administrative Distance?

- **A.** Longest Prefix Match resolves specificity BEFORE comparing AD
- **B.** /16 drops packets
- **C.** AD only works in IPv6
- **D.** Connected beats /32

**12.** `[L2 · CCNA]` Contrast a standard Static Route against a Floating Static Route.

- **A.** Floating floats packets via Wi-Fi
- **B.** Standard uses BGP
- **C.** Standard static uses AD 1; Floating sets AD > OSPF (e.g. 150) backup
- **D.** No difference

**13.** `[L2 · CCNA]` Why must every router in an OSPF network adjust `reference-bandwidth` consistently?

- **A.** Makes fiber faster
- **B.** Default 100 Mbps gives 1G, 10G & 100G links identical cost `1`!
- **C.** Stops ARP
- **D.** Reduces CPU temperature

**14.** `[L2 · CCNA]` What role do the DR (`Designated Router`) and BDR play on Ethernet switches linking 6 OSPF routers?

- **A.** Centralizes LSAs via DR/BDR giving O(N) peers rather than O(N^2) mesh
- **B.** Blocks Area 0
- **C.** Acts as DHCP server
- **D.** Replaces NAT

**15.** `[L2 · CCNA]` Why place Loopback interfaces on routers when running OSPFv2?

- **A.** Blocks ICMP
- **B.** Encrypts packets
- **C.** Increases physical ports
- **D.** Software loopbacks never drop on link cuts, stabilizing Router-IDs

**16.** `[L2 · CCNA]` Explain why Link-State routing (`OSPF`) handles complex multi-path campuses better than Distance Vector (`RIP`).

- **A.** OSPF caps at 5 hops
- **B.** RIP counts <=15 hops blindly; OSPF computes true bandwidth SPF trees
- **C.** Identical behavior
- **D.** RIP is faster

**17.** `[L2 · CCNA]` How does `CEF (Cisco Express Forwarding)` speed up packet switching inside IOS routers?

- **A.** Compresses HTTP
- **B.** Pre-builds FIB + L2 rewrite tables in ASIC avoiding slow CPU paths
- **C.** Uses Hub mode
- **D.** Turns off routing tables

**18.** `[L2 · CCNA]` Why configure `ipv6 route ::/0 <next-hop>` with a link-local next-hop AND outgoing interface?

- **A.** IPv6 lacks masks
- **B.** Disables SLAAC
- **C.** Replaces DNS
- **D.** Link-local `fe80::` repeats per port so IOS needs the exit interface

**19.** `[L2 · CompTIA-Sec+]` How does setting `passive-interface default` harden OSPF without disabling routing?

- **A.** Deletes Area 0
- **B.** Advertises subnet via LSAs while blocking Hello neighbor peering
- **C.** Stops advertising subnet
- **D.** Turns off Ethernet

**20.** `[L2 · CCNA]` Why does Equal-Cost Multipath (ECMP) improve resilience automatically?

- **A.** Turns off STP
- **B.** Deletes ARP
- **C.** Installs equal-cost next-hops into RIB/CEF sharing load + failover
- **D.** Doubles MTU

**21.** `[L3 · CCNA]` Which IOS commands advertise ONLY interface `10.5.5.1/30` directly into OSPF Area 0 cleanly?

- **A.** switchport trunk vlan 1
- **B.** network 10.0.0.0 0.255.255.255
- **C.** `network 10.5.5.0 0.0.0.3 area 0` (or interface `ip ospf 1 area 0`)
- **D.** ip route 10.5.5.0

**22.** `[L3 · CCNA]` Which IOS command enables OSPF directly on an interface without calculating inverse wildcard masks?

- **A.** router-id area 0
- **B.** ip ospf 1 area 0 (in interface configuration mode)
- **C.** passive-interface area 0
- **D.** auto-cost area 0

**23.** `[L3 · CCNA]` Compute OSPF cost on a `1000 Mbps` (1 Gbps) port with `reference-bandwidth 100000`.

- **A.** 10
- **B.** 1
- **C.** 1000
- **D.** 100

**24.** `[L3 · CCNA]` In `lookup_longest_prefix('10.20.3.4', ...)`, static `0.0.0.0/0(AD 1)` vs OSPF `10.20/16(110)` picks?

- **A.** Tie
- **B.** None
- **C.** 10.20.0.0/16 (prefixlen 16 beats default 0)
- **D.** 0.0.0.0/0 (AD 1 beats 110)

**25.** `[L3 · CCNA]` Compute shortest OSPF path cost `A->C` when `A->B=4`, `B->C=3`, and `A->C=12` using `shortest_path_ospf`.

- **A.** 4
- **B.** 7 (`A->B->C`)
- **C.** 3
- **D.** 12

**26.** `[L3 · CCNA]` Inspect `check_ospf_adjacency` when R1 uses `hello=10` and R2 uses `hello=30` (all else equal).

- **A.** duplicate_router_id
- **B.** mismatches=['hello_sec']
- **C.** full_adjacency=True
- **D.** mismatches=['mtu']

**27.** `[L3 · CCNA]` Which IOS command verifies exact OSPF cost, Hello/Dead timers, DR/BDR, and area on `Gi0/0`?

- **A.** show etherchannel
- **B.** show interfaces trunk
- **C.** show ip ospf interface Gi0/0
- **D.** show arp

**28.** `[L3 · CCNA]` Which IOS command configures a static `/24` branch route `192.168.50.0/24` via next-hop `10.1.1.2`?

- **A.** ip route 192.168.50.0 255.255.255.0 10.1.1.2
- **B.** ip route 192.168.50.0 0.0.0.255 10.1.1.2
- **C.** route add 192.168.50.0
- **D.** network 192.168.50.0

**29.** `[L3 · Shell-Bash]` In Bash `test_bash_sh`, `audit_ospf_router_config` validates a text config file. Why does it fail without `router-id`?

- **A.** Syntax error
- **B.** Dynamic RIDs shift unpredictably across reboots when IP interfaces change
- **C.** Disables SSH
- **D.** Breaks VLANs

**30.** `[L3 · CCNA]` Which command resets an active OSPF process cleanly after setting a new explicit `router-id`?

- **A.** no ip routing
- **B.** shutdown
- **C.** clear ip ospf process
- **D.** reload now

**31.** `[L4 · CCNA]` OSPF neighbors R1 and R2 oscillate continuously between `EXSTART` and `DOWN` across an IPsec tunnel. Inspect interfaces!

- **A.** Loopback missing
- **B.** Wrong static DNS
- **C.** IPsec tunnel shrank R2 MTU to 1400 stalling DBD packets (`MTU mismatch`)
- **D.** ECMP full

**32.** `[L4 · CCNA]` Config has `network 10.10.1.0 0.0.0.255 area 0`, yet `Gi0/1` (`10.10.2.1/24`) stays absent from OSPF. Why?

- **A.** MTU 1500 failed
- **B.** Area 0 blocks `.2`
- **C.** AD too high
- **D.** 3rd-octet mismatch misses `10.10.2.0`; use exact wildcard or intf mode

**33.** `[L4 · CCNA]` R1 learns `172.16.40.0/24` via OSPF, yet an intern adds `ip route 172.16.40.0 255.255.255.0 Null0` (AD 1). Result?

- **A.** Identical `/24` prefix ties to Static AD 1 over OSPF AD 110 -> blackhole!
- **B.** OSPF ignores Null0
- **C.** Only slows traffic
- **D.** Routes over LTE

**34.** `[L4 · CCNA]` Primary ISP recovers yet packets stick on backup static route configured with default `AD 1`. Why?

- **A.** Missing loopback
- **B.** LTE is faster
- **C.** AD 1 beats OSPF AD 110 so floating static stays active post-recovery
- **D.** DNS cached

**35.** `[L4 · CCNA]` An OSPF router drops incoming packets on a Loopback-less router after `Gi0/0` goes down, changing its dynamic RID. Why?

- **A.** Ethernet cable fault
- **B.** HSRP shifted
- **C.** RAM expired
- **D.** Dynamic physical RID flipped when interface dropped, resetting peers

**36.** `[L4 · CCNA]` Why does setting `ip ospf network point-to-point` on a dedicated two-router fiber link speed up OSPF convergence?

- **A.** Doubles RefBW
- **B.** Enables RIP
- **C.** Disables Area 0
- **D.** Skips needless 40s DR/BDR wait on dedicated 2-router point links

**37.** `[L4 · CCNA]` Trace `lookup_longest_prefix` with an empty/non-matching `routes` list (no `0.0.0.0/0` default). Outcome?

- **A.** Floods all ports
- **B.** Translates NAT
- **C.** Picks random route
- **D.** Returns `None` — router drops packet and replies ICMP Unreachable

**38.** `[L4 · CCNA]` Edge R1 sets `default-information originate always` even after its own ISP link fails. Risk?

- **A.** Fixes DNS
- **B.** Speeds up internet
- **C.** Standard practice everywhere
- **D.** `always` attracts all campus internet traffic into R1's dead link

**39.** `[L4 · CompTIA-Sec+]` Why do security teams audit `show ip route` for unexpected `/32` or `/25` overrides in SOC monitoring?

- **A.** Hyper-specific injected routes hijack flows past firewalls via LPM
- **B.** /32 routes crash switches
- **C.** OSPF forbids /25
- **D.** Static uses UDP

**40.** `[L4 · CCNA]` R1 & R2 already elected R2 as DR. Now R3 boots on same LAN with priority `255`. Who is DR?

- **A.** All crash
- **B.** R1 wins
- **C.** R2 remains DR (`non-preemptive` DR election) until R2 fails or OSPF resets!
- **D.** R3 takes over immediately

**41.** `[L5 · CCNA]` Design a high-availability campus core routing architecture linking two ISPs and 12 internal OSPF routers.

- **A.** Static-only routes across 12 routers
- **B.** Connect ISPs directly to workstations
- **C.** Area 0, RefBW 100k, explicit RID, passive-default, SHA auth, float backup
- **D.** Leave passive off everywhere and use RIP

**42.** `[L5 · CompTIA-Sec+]` Why pair `passive-interface default` alongside OSPF cryptographic neighbor auth?

- **A.** Makes cables glow
- **B.** Compresses LSAs
- **C.** `passive` locks user LANs while `SHA` guards router transit trunks
- **D.** Replaces firewall

**43.** `[L5 · CCNA]` Why avoid unconditionally setting `default-information originate always` in dual-ISP OSPF?

- **A.** Attracting flows during local ISP loss blackholes WAN; track health
- **B.** Simpler config means higher uptime
- **C.** Saves RAM
- **D.** Always guarantees redundancy

**44.** `[L5 · Roadmap-Cyber]` How do `shortest_path_ospf` and `check_ospf_adjacency` de-risk weekend cutovers?

- **A.** Replaces BGP
- **B.** Tests Ethernet voltage
- **C.** Simulates failover paths cleanly and flags MTU/timer errors offline
- **D.** Compiles C++

**45.** `[L5 · CCNA]` Compare symmetric OSPF path costs against asymmetric paths through stateful inspection firewalls.

- **A.** Firewalls disable OSPF
- **B.** Stateful firewalls track nothing
- **C.** Stateful firewalls drop asymmetric returns lacking initial SYN entry!
- **D.** Asymmetric is always better

**46.** `[L5 · CCNA]` Recommend the cleanest OSPF deployment checklist reducing copy-paste typos across 30 branch routers.

- **A.** Explicit RID, RefBW 100k, intf `ip ospf`, passive-default, SHA auth
- **B.** Clear OSPF daily via cron
- **C.** Dynamic RIDs and `/8` network statements
- **D.** Leave default 100M RefBW

**47.** `[L5 · CCNA]` Justify using `Null0` blackhole summary static routes cleanly at an enterprise perimeter.

- **A.** Drops unallocated sub-blocks cleanly avoiding perimeter routing loops
- **B.** Deletes customer traffic
- **C.** Slows down switches
- **D.** Breaks DNS

**48.** `[L5 · CCNA]` Why must `lookup_longest_prefix` test binary CIDR containment rather than `.startswith()`?

- **A.** IPv4 has letters
- **B.** String prefix matches corrupt octets; bitwise CIDR check stays exact
- **C.** Random choice works
- **D.** Strings are faster

**49.** `[L5 · CCNA]` How does `check_ospf_adjacency` guarantee fast fault isolation during emergency SOC/NOC bridges?

- **A.** Deletes Area 0
- **B.** Blocks SSH
- **C.** Isolates Area, Timer, Subnet, MTU & RID defects fast lowering MTTR
- **D.** Reboots routers automatically

**50.** `[L5 · CCNA]` Synthesize how Unit 08 Subnetting + Unit 09 VLANs + Unit 11 Routing form one cohesive enterprise network.

- **A.** Subnetting disables OSPF
- **B.** Clean VLSM blocks align 1:1 onto L2 VLANs and summarize cleanly in OSPF
- **C.** MACs replace IPs
- **D.** Routing replaces VLANs
