# Unit 07 Summative 50-Question Mastery Exam (Zero Spoilers)

50 comprehensive items (`10 L1`, `10 L2`, `10 L3`, `10 L4`, `10 L5`). Teacher key is stored separately in [unit-test-50-answer-key.md](./unit-test-50-answer-key.md).

---

**1.** `[L1 · CCNA]` Which OSI layer handles physical electrical signals, light pulses, and cables?

- **A.** Layer 7 Application
- **B.** Layer 1 Physical
- **C.** Layer 3 Network
- **D.** Layer 2 Data Link

**2.** `[L1 · CCNA]` Which OSI layer handles end-to-end logical IP addressing and routing?

- **A.** Layer 5
- **B.** Layer 3
- **C.** Layer 4
- **D.** Layer 2

**3.** `[L1 · CCNA]` Which OSI layer establishes TCP/UDP ports and reliable segmentation?

- **A.** Layer 4
- **B.** Layer 3
- **C.** Layer 2
- **D.** Layer 6

**4.** `[L1 · CCNA]` Which OSI layer handles data formatting, character encoding, and encryption?

- **A.** Layer 7
- **B.** Layer 5
- **C.** Layer 6 Presentation
- **D.** Layer 3

**5.** `[L1 · CCNA]` Which network topology connects all devices to a central switch?

- **A.** Bus
- **B.** Ring
- **C.** Daisy Chain
- **D.** Star

**6.** `[L1 · CCNA]` Which connector terminates standard Cat6/Cat6a Ethernet patch cables?

- **A.** BNC
- **B.** LC Fiber
- **C.** RJ45 (8P8C)
- **D.** DB9

**7.** `[L1 · CCNA]` What does `UTP` stand for?

- **A.** Unshielded Twisted Pair
- **B.** Universal Trunk Port
- **C.** Unified Transport Protocol
- **D.** User Terminal Path

**8.** `[L1 · CCNA]` What hex string represents an Ethernet broadcast destination MAC?

- **A.** 00:00:00:00:00:00
- **B.** 127.0.0.1
- **C.** FE80::1
- **D.** FF:FF:FF:FF:FF:FF

**9.** `[L1 · CCNA]` What table does a Layer 2 switch store MAC-to-port bindings in?

- **A.** Routing RIB
- **B.** DNS Zone
- **C.** CAM (MAC Address) Table
- **D.** ARP Cache

**10.** `[L1 · CCNA]` Which IOS command sets a switch login legal warning banner?

- **A.** banner motd #Authorized Only#
- **B.** show vlan
- **C.** ip route
- **D.** hostname SW1

**11.** `[L2 · CCNA]` Why are copper pairs twisted inside a Cat6 cable?

- **A.** Extends length to 5 km
- **B.** Increases wire thickness
- **C.** Carries light signals
- **D.** Cancels electromagnetic crosstalk between adjacent pairs

**12.** `[L2 · CCNA]` Contrast Multi-Mode Fiber (MMF) and Single-Mode Fiber (SMF).

- **A.** SMF is orange
- **B.** Identical cores
- **C.** MMF reaches 80 km
- **D.** MMF serves short campus links; SMF uses single-mode laser over km

**13.** `[L2 · CCNA]` Explain why switches drop `CRC` / `FCS` corrupt frames in Store-and-Forward mode.

- **A.** Assigns IP addresses
- **B.** Encrypts frame payload
- **C.** Prevents broken packets wasting downstream bandwidth and CPU cycles
- **D.** Fixes cabling automatically

**14.** `[L2 · CCNA]` How does `unknown unicast flooding` differ from `forwarding` on a switch?

- **A.** Identical
- **B.** Flooding always drops
- **C.** Forwarding uses IP only
- **D.** Floods unknown unicast out other ports; unicasts once MAC is learned

**15.** `[L2 · CCNA]` Contrast a legacy Ethernet Hub (L1) and a modern Ethernet Switch (L2).

- **A.** Switches have 1 collision domain total
- **B.** Hubs route IPv6
- **C.** Hubs run faster
- **D.** Hub repeats to all ports; switch isolates per-port collisions

**16.** `[L2 · CCNA]` Why does a router NOT forward Ethernet Layer 2 broadcasts (`FF:FF:FF:FF:FF:FF`) across subnets?

- **A.** Broadcasts are encrypted
- **B.** Routers lack MACs
- **C.** Routers only speak USB
- **D.** Prevents local LAN ARP/discovery noise from flooding the entire internet

**17.** `[L2 · CCNA]` Explain the role of the EtherType field (`0x0800` vs `0x86DD` vs `0x0806`) in an Ethernet frame.

- **A.** Identifies encapsulated L3 payload (`IPv4`, `IPv6`, or `ARP`)
- **B.** Sets cable speed
- **C.** Tracks switch VLAN
- **D.** Stores TTL

**18.** `[L2 · CCNA]` Contrast full-duplex and half-duplex Ethernet.

- **A.** Identical
- **B.** Half-duplex is faster
- **C.** Full-duplex uses coax
- **D.** Full-duplex sends+receives simultaneously; half-duplex runs CSMA/CD

**19.** `[L2 · CCNA]` Why is `transport input telnet` insecure on switch VTY lines?

- **A.** Telnet runs only on fiber
- **B.** Telnet uses too much RAM
- **C.** Telnet transmits admin credentials and commands in plaintext
- **D.** Telnet disables ARP

**20.** `[L2 · CCNA]` How does `service password-encryption` help (and still fall short of `enable secret`)?

- **A.** Uses AES-256-GCM
- **B.** Hides plaintext config strings weakly (Type 7); use `enable secret`
- **C.** Blocks SSH
- **D.** Encrypts packets

**21.** `[L3 · CCNA]` Convert hexadecimal `0xC0` (first octet of `192.168.1.1`) to decimal.

- **A.** 224
- **B.** 200
- **C.** 192
- **D.** 168

**22.** `[L3 · CCNA]` Convert decimal `168` to 8-bit binary.

- **A.** 11000000
- **B.** 10101000
- **C.** 11001000
- **D.** 10101010

**23.** `[L3 · CCNA]` How many cables are required to fully mesh 4 core routers?

- **A.** 6
- **B.** 12
- **C.** 4
- **D.** 8

**24.** `[L3 · CCNA]` Select cable medium for a 90 m office desk run (`select_fiber_medium 90`).

- **A.** Token Ring
- **B.** SMF
- **C.** MMF
- **D.** CAT6A

**25.** `[L3 · CCNA]` Select cable medium for a 4,000 m inter-building campus link.

- **A.** Bluetooth
- **B.** SMF
- **C.** CAT6A
- **D.** MMF

**26.** `[L3 · CCNA]` In `map_osi_layer(4)`, what PDU name is returned?

- **A.** Packet
- **B.** Segment
- **C.** Frame
- **D.** Bits

**27.** `[L3 · CCNA]` A switch receives a frame from `00:11` on `Gi0/3` destined for `00:22` (learned on `Gi0/5`). Action?

- **A.** ROUTE
- **B.** DROP_SAME_PORT:Gi0/3
- **C.** FORWARD:Gi0/5
- **D.** FLOOD_EXCEPT:Gi0/3

**28.** `[L3 · CompTIA-Sec+]` With `arp_table=[('10.0.0.1','AA:11'),('10.0.0.2','BB:22'),('10.0.0.1','CC:33')]`, `detect_arp_spoofing` gives?

- **A.** ['10.0.0.2']
- **B.** ['AA:11']
- **C.** ['10.0.0.1']
- **D.** []

**29.** `[L3 · CCNA]` Which IOS command verifies learned MAC addresses on a Cisco switch?

- **A.** ping 127.0.0.1
- **B.** ls -Z
- **C.** show mac address-table
- **D.** show ip route

**30.** `[L3 · CCNA]` Which IOS command saves active RAM running configuration to startup NVRAM?

- **A.** copy running-config startup-config
- **B.** show version
- **C.** erase startup-config
- **D.** reload

**31.** `[L4 · CCNA]` A workstation moves from port `Gi0/1` to `Gi0/8` on the same switch. What happens when it transmits?

- **A.** Switch drops all frames for 5 minutes
- **B.** IP changes automatically
- **C.** Switch updates CAM entry for that MAC to `Gi0/8` immediately
- **D.** Router crashes

**32.** `[L4 · CCNA]` A technician swaps a Cisco console cable (`rollover`) with an Ethernet patch cable and sees garbage/no output. Why?

- **A.** Switch lacks IP
- **B.** MAC address expired
- **C.** Cat6 is too fast
- **D.** RS-232 serial pinouts differ physically from 802.3 Ethernet pairs

**33.** `[L4 · CCNA]` Two switches connect over MMF using incompatible 1000BASE-SX vs 1000BASE-LX optics. Symptom?

- **A.** Duplex halves only
- **B.** Link stays down/err-disabled due to mismatched 850nm vs 1310nm wavelengths
- **C.** ARP spoofs
- **D.** VLAN 1 deletes

**34.** `[L4 · CCNA]` A network slows to a crawl and Wireshark reveals 50,000 duplicate ARP broadcasts/sec circulating endlessly. Cause?

- **A.** Expired SSH key
- **B.** Unchecked Layer 2 switch loop causing a broadcast storm (no STP!)
- **C.** Bad SSD
- **D.** Wrong timezone

**35.** `[L4 · CompTIA-Sec+]` Why can `arp -a` on a victim PC reveal an active ARP MITM attack?

- **A.** Distinct IPs (`.1` gateway and `.55` host) share one attacker MAC!
- **B.** All entries disappear
- **C.** MAC changes to IPv6
- **D.** Port 443 closes

**36.** `[L4 · CCNA]` Why did `simulate_cam_switch` drop a frame when `cam[dst] == in_port`?

- **A.** Frame was TCP
- **B.** Switch out of RAM
- **C.** VLAN mismatch
- **D.** Same collision segment handles local traffic; echo wastes frames

**37.** `[L4 · CompTIA-A+]` A new Cat6 wall jack connects at 100 Mbps instead of 1000 Mbps. Cable tester shows Pin 7-8 open. Diagnose!

- **A.** Switch only speaks IPv6
- **B.** Needs SMF fiber
- **C.** 1000BASE-T uses all 4 copper pairs (8 wires); 100BASE-TX needs 2
- **D.** Bad DNS

**38.** `[L4 · CCNA]` Why shouldn't switch ports carry `speed 1000` hardcoded on one side while the other runs `auto`?

- **A.** Stops SSH
- **B.** Breaks MAC learning
- **C.** Deletes VLANs
- **D.** Disabling auto-negotiation on one side often forces duplex mismatch on peer

**39.** `[L4 · CompTIA-Sec+]` Why do modern switches restrict MAC table capacity (e.g. 8,192 entries), and what happens if flooded?

- **A.** MAC floods fill the CAM table, forcing hub-style traffic broadcasts
- **B.** Converts to SMF
- **C.** Encrypts frames
- **D.** Switch reboots cleanly

**40.** `[L4 · CompTIA-Sec+]` Why is `banner motd` legally important before login prompts?

- **A.** Displays legal notice banning unauthorized login (never 'Welcome')
- **B.** Configures VLAN 1
- **C.** Hashes passwords
- **D.** Blocks brute force

**41.** `[L5 · CCNA]` Design the physical uplink and topology connecting 4 campus buildings 800m apart to a central core.

- **A.** Star/Spine-Leaf over redundant SMF fiber trunks with dual LACP
- **B.** Single Cat6 daisy chain
- **C.** Wi-Fi mesh only
- **D.** Full-mesh Cat5

**42.** `[L5 · CCNA]` Defend using OSI bottom-up troubleshooting (`L1 -> L2 -> L3 -> L7`) when a workstation loses network access.

- **A.** Skips physical checks
- **B.** Catches unplugged patch cords early before wasting time on DNS logs
- **C.** Replaces router first
- **D.** Starts at Browser CSS

**43.** `[L5 · CompTIA-Sec+]` Critique connecting an unmanaged $15 mini-switch under a desk into an enterprise jack.

- **A.** Doubles fiber distance
- **B.** Improves STP
- **C.** Triggers multi-MAC loops and breaks single-host port security
- **D.** Adds Layer 3 routing

**44.** `[L5 · CCNA]` Select the best switch management lockdown baseline before putting a switch in a wiring closet.

- **A.** No passwords for speed
- **B.** Kill Telnet/HTTP, use SSHv2, `enable secret`, timeouts, shut unused
- **C.** Leave default admin/admin
- **D.** Enable Telnet everywhere

**45.** `[L5 · CCNA]` Explain why a Layer 2 broadcast storm hurts Availability far more severely than a single dropped TCP packet.

- **A.** TCP lacks ports
- **B.** Switches delete MACs
- **C.** Broadcasts bypass fiber
- **D.** Unchecked L2 broadcasts replicate wire-speed and stall CPUs fast

**46.** `[L5 · CompTIA-Sec+]` Compare copper UTP vs fiber optic cabling for high-security government/defense server rooms.

- **A.** Copper is immune to tapping
- **B.** Fiber leaks zero RF emanations and resists electromagnetic wiretapping/EMI
- **C.** Copper runs 10 km
- **D.** Both emit RF equally

**47.** `[L5 · CCNA]` Why map security incidents explicitly to an OSI layer during team handoffs?

- **A.** Isolates L1 cable/L2 ARP bugs rapidly from L3 routing or L7 HTTP
- **B.** Shortens passwords
- **C.** Disables ARP
- **D.** Replaces Wireshark

**48.** `[L5 · CCNA]` Recommend how to protect an enterprise access LAN from both ARP spoofing and CAM table flooding.

- **A.** Combine Port Security + DHCP Snooping + Dynamic ARP Inspection
- **B.** Use Cat5 only
- **C.** Disable Ethernet
- **D.** Replace switches with hubs

**49.** `[L5 · CCNA]` How does `verify_l2_segment` help students connect Unit 01 binary/hex to real packet headers?

- **A.** Edits crontab
- **B.** Ignores binary
- **C.** Only computes watts
- **D.** Links 48-bit hex MACs/OUIs straight to switch forwarding tables

**50.** `[L5 · CCNA]` Justify testing Ethernet link light, duplex, and `show mac address-table` before running packet captures.

- **A.** Packet captures break copper
- **B.** Skip L1 always
- **C.** MAC tables encrypt TCP
- **D.** Proves physical link and L2 reachability exist before L3/L7 checks
