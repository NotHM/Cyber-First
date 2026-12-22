# Unit 08 Summative 50-Question Mastery Exam (Zero Spoilers)

50 comprehensive items (`10 L1`, `10 L2`, `10 L3`, `10 L4`, `10 L5`). Teacher key is stored separately in [unit-test-50-answer-key.md](./unit-test-50-answer-key.md).

---

**1.** `[L1 · CCNA]` How many bits are in an IPv4 address?

- **A.** 128
- **B.** 16
- **C.** 48
- **D.** 32

**2.** `[L1 · CCNA]` What dotted-decimal mask corresponds to `/24`?

- **A.** 255.255.0.0
- **B.** 255.255.255.128
- **C.** 255.0.0.0
- **D.** 255.255.255.0

**3.** `[L1 · CCNA]` Which IPv4 address tests the local host's TCP/IP stack internally (`localhost`)?

- **A.** 10.0.0.1
- **B.** 192.168.1.1
- **C.** 169.254.1.1
- **D.** 127.0.0.1

**4.** `[L1 · CCNA]` Which well-known port does SSH use?

- **A.** 22
- **B.** 80
- **C.** 21
- **D.** 25

**5.** `[L1 · CCNA]` Which well-known port does unencrypted HTTP use?

- **A.** 443
- **B.** 53
- **C.** 80
- **D.** 22

**6.** `[L1 · CCNA]` Which ports do DHCP servers/clients use (`UDP`)?

- **A.** 20/21
- **B.** 137/138
- **C.** 161/162
- **D.** 67/68

**7.** `[L1 · CCNA]` Which well-known port does NTP time sync use (`UDP`)?

- **A.** 123
- **B.** 53
- **C.** 443
- **D.** 161

**8.** `[L1 · CCNA]` Which TCP flags appear in the 3-way handshake?

- **A.** WHOIS, DIG, ARP
- **B.** FIN, RST, PSH
- **C.** GET, POST, PUT
- **D.** SYN, SYN-ACK, ACK

**9.** `[L1 · CompTIA-A+]` Which registered port does RDP (Remote Desktop Protocol) use?

- **A.** 3306
- **B.** 5432
- **C.** 3389
- **D.** 22

**10.** `[L1 · CCNA]` Which protocol tests reachability using Echo Request/Reply?

- **A.** ARP
- **B.** ICMP
- **C.** SMTP
- **D.** TCP

**11.** `[L2 · CCNA]` Why do RFC 1918 private addresses need NAT to reach public web servers?

- **A.** Private IPs are 48 bits
- **B.** Private `10/8`, `172.16/12`, `192.168/16` never route on ISPs
- **C.** ISPs block DNS
- **D.** NAT encrypts payloads

**12.** `[L2 · CCNA]` Contrast TCP flow control (sliding window) with UDP.

- **A.** TCP skips checksums
- **B.** Identical
- **C.** UDP guarantees delivery
- **D.** TCP throttles via flow-control window; UDP sends without feedback

**13.** `[L2 · CCNA]` Why does a DHCP client temporarily configure `169.254.x.x` (`APIPA`)?

- **A.** Allows limited local link communication when no DHCP server responds
- **B.** Indicates static DNS
- **C.** Grants public internet
- **D.** Signals hardware fire

**14.** `[L2 · CCNA]` Explain why IPv6 eliminates mandatory NAT for address conservation.

- **A.** 128-bit space gives ~3.4e38 addresses, ending public scarcity
- **B.** IPv6 compresses to 16 bits
- **C.** NAT is banned by HTTP
- **D.** IPv6 lacks routers

**15.** `[L2 · CCNA]` Contrast `SLAAC` and stateful `DHCPv6`.

- **A.** SLAAC runs only on IPv4
- **B.** SLAAC self-configures from RAs; stateful DHCPv6 tracks leases
- **C.** DHCPv6 uses ARP
- **D.** Identical

**16.** `[L2 · CCNA]` Why are `Ephemeral / Dynamic Ports` (`49152–65535`) allocated per client tab?

- **A.** Firewalls require 49152
- **B.** Allows one PC many concurrent connections to the same IP:443
- **C.** Servers listen on 65000 only
- **D.** DNS requires them

**17.** `[L2 · Roadmap-Cyber]` Contrast `NAS` and `SAN` protocols.

- **A.** Identical
- **B.** SAN cannot mount disks
- **C.** NAS requires Fibre Channel
- **D.** NAS serves SMB/NFS file shares; SAN serves iSCSI/FC block disks

**18.** `[L2 · CCNA]` Why does DNS run primarily over UDP port 53 yet switch to TCP port 53 for large payloads?

- **A.** TCP is unencrypted
- **B.** Short lookups fit in UDP 53; zone transfers/DNSSEC fall back to TCP
- **C.** UDP cannot use port 53
- **D.** DNS uses port 80

**19.** `[L2 · CCNA]` Explain `Default Gateway` in host IP configuration.

- **A.** Broadcast address
- **B.** Switch MAC
- **C.** Local DNS server
- **D.** Local router gateway IP where hosts send off-subnet packets

**20.** `[L2 · CCNA]` Why do routers strip and rebuild Layer 2 Ethernet MAC headers at every hop while keeping Layer 3 IP src/dst intact?

- **A.** Routers drop IPs
- **B.** MACs route globally
- **C.** MACs change per Layer 2 hop; IPs stay end-to-end source/dest
- **D.** IP changes at every switch

**21.** `[L3 · CCNA]` Compute dotted subnet mask for `/27`.

- **A.** 255.255.255.192
- **B.** 255.255.255.240
- **C.** 255.255.255.224
- **D.** 255.255.255.248

**22.** `[L3 · CCNA]` Compute usable host count for `/25`.

- **A.** 254
- **B.** 62
- **C.** 126
- **D.** 30

**23.** `[L3 · CCNA]` Given `10.10.5.77/28`, compute Network ID and Broadcast.

- **A.** .72 and .87
- **B.** .0 and .255
- **C.** .64 and .79
- **D.** .64 and .95

**24.** `[L3 · CCNA]` What wildcard mask matches `255.255.252.0` (`/22`)?

- **A.** 0.0.1.255
- **B.** 0.0.7.255
- **C.** 0.0.3.255
- **D.** 0.0.0.255

**25.** `[L3 · CCNA]` Which subnet prefix satisfies a department needing `55` usable host IPs with minimal waste?

- **A.** /27 (30)
- **B.** /25 (126)
- **C.** /24 (254)
- **D.** /26 (62)

**26.** `[L3 · CCNA]` Expand compressed IPv6 `2001:db8:1::a:1` into all 8 full 4-digit hextets.

- **A.** 2001:0db8:0001:0000:0000:0000:000a:0001
- **B.** 2001:db8:1:0:0:a:1
- **C.** 2001:0db8:0001:0000:000a:0001
- **D.** 2001:0db8::0001:000a:0001

**27.** `[L3 · CCNA]` Classify `172.24.10.5` using `classify_ipv4_scope`.

- **A.** APIPA
- **B.** PUBLIC
- **C.** RFC1918_PRIVATE
- **D.** LOOPBACK

**28.** `[L3 · CCNA]` Classify port `3306` (MySQL) via `classify_iana_port`.

- **A.** REGISTERED
- **B.** DYNAMIC
- **C.** EPHEMERAL
- **D.** WELL_KNOWN

**29.** `[L3 · CCNA]` What does `compute_ipv4_subnet('10.0.0.1/31')['usable_hosts']` return?

- **A.** 2
- **B.** 1
- **C.** 4
- **D.** 0

**30.** `[L3 · Roadmap-Cyber]` Which command inspects open listening TCP/UDP sockets and PIDs on modern Linux?

- **A.** ss -tulpn
- **B.** chmod 644
- **C.** tar -tzf
- **D.** ls -la

**31.** `[L4 · CCNA]` A host has IP `192.168.10.20/24` and default gateway `192.168.20.1`. What breaks?

- **A.** Loopback fails
- **B.** Local `.25` pings fail
- **C.** Gateway sits outside host subnet mask so off-LAN packets fail!
- **D.** Switch melts

**32.** `[L4 · CCNA]` Two VLANs are assigned `10.1.0.0/24` and `10.1.0.128/25`. Why does the router reject the config?

- **A.** Masks too small
- **B.** Subnets overlap (`10.1.0.128/25` is already inside `10.1.0.0/24`)!
- **C.** Private IPs illegal
- **D.** Needs IPv6

**33.** `[L4 · CCNA]` A `traceroute` reaches hop 4 (`198.51.100.1`), then prints `* * *` for hops 5–30. Two probable causes?

- **A.** Bad cat6 at desk
- **B.** Missing keyboard
- **C.** Firewall filters ICMP TTL Exceeded or traffic drops past hop 4
- **D.** Loopback broke

**34.** `[L4 · CCNA]` Why did `allocate_vlsm('10.20.0.0/26', [('A', 40), ('B', 40)])` raise `ValueError: Supernet exhausted`?

- **A.** Two 40-host subnets need `/26` each (128 IPs total), overflowing `/26`!
- **B.** A and B must be /30
- **C.** Supernet must be 192.168
- **D.** Python bug

**35.** `[L4 · CompTIA-Sec+]` A network scan shows UDP port 161 (SNMPv2) and TCP port 21 (FTP) open to the internet. Risk?

- **A.** UDP 161 is encrypted
- **B.** Cleartext FTP leaks passwords; SNMPv2 risks community brute-force
- **C.** FTP uses SSH
- **D.** Safe if /24

**36.** `[L4 · CCNA]` Why does `198.51.100.10` fail `ip.is_private` vs RFC 1918 checks in Python 3.15?

- **A.** SyntaxError
- **B.** Python ignores /24
- **C.** 198.51.100 is IPv6
- **D.** `ipaddress.is_private` flags RFC 5737 TEST-NETs; check RFC 1918 nets

**37.** `[L4 · Roadmap-Cyber]` Wireshark shows repeated `SYN -> [no SYN-ACK]` toward `10.20.0.5:443`. Diagnose.

- **A.** ARP poisoned
- **B.** Silent firewall drop or filtered port 443 (`RST` means closed port)
- **C.** DNS failed
- **D.** UDP failed

**38.** `[L4 · CCNA]` Why do clients still reach `10.0.0.50` on the same LAN even if Default Gateway fails?

- **A.** Same-subnet traffic uses ARP + L2 switching bypassing the router
- **B.** Switch guesses IP
- **C.** UDP bypasses subnet
- **D.** DNS routes locally

**39.** `[L4 · CCNA]` A developer configures subnet mask `255.255.255.252` (`/30`) for a 5-PC office. What happens?

- **A.** Turns into IPv6
- **B.** Disables TCP
- **C.** Only 2 usable IPs exist; 3 PCs get IP conflicts or cannot connect!
- **D.** Works for 10 PCs

**40.** `[L4 · CCNA]` Why does `diagnose_ip_dhcp 169.254.99.4` print `APIPA_DHCP_FAIL`?

- **A.** DNS error
- **B.** Normal production router IP
- **C.** APIPA link-local IP shows DHCP Offer/Ack timed out cleanly
- **D.** Loopback IP

**41.** `[L5 · CCNA]` Design non-overlapping VLSM in `172.16.10.0/24` for 110, 50, 20 hosts & two `/30`s.

- **A.** Put WAN at .0/30 first then /25 at .4
- **B.** /25 (.0), /26 (.128), /27 (.192), /30 (.224 & .228) — 0 overlaps
- **C.** Use 169.254/16
- **D.** Give everyone /24

**42.** `[L5 · CompTIA-Sec+]` Defend migrating from legacy FTP/Telnet/HTTP to SSH/SFTP/HTTPS across every campus device.

- **A.** Bypasses subnet masks
- **B.** Removes need for switches
- **C.** Makes packets larger only
- **D.** Stops plaintext eavesdropping, session hijack, and wire tampering

**43.** `[L5 · CCNA]` Evaluate using `ipaddress` stdlib validation instead of regex-only string parsing in network automation scripts.

- **A.** Regex is faster always
- **B.** Catches invalid `300.x` octets and computes exact broadcast masks
- **C.** Regex handles VLSM
- **D.** ipaddress requires root

**44.** `[L5 · CCNA]` Select the best dual-stack migration plan introducing IPv6 without breaking IPv4 services.

- **A.** Leave IPv6 firewall wide open
- **B.** Block ICMPv6 completely
- **C.** Disable IPv4 overnight
- **D.** Run Dual Stack (IPv4 + IPv6) with parity firewall ACLs on both

**45.** `[L5 · CCNA]` Critique blocking ALL ICMP packets blindly on corporate firewalls.

- **A.** Breaks Path MTU Discovery & IPv6 ND; allow core ICMP types
- **B.** Always block 100% ICMP
- **C.** ICMP causes Wi-Fi fires
- **D.** Stops SQL injection

**46.** `[L5 · Roadmap-Cyber]` Recommend storage architecture for high-speed VMware ESXi datastore LUNs vs shared team PDF folders.

- **A.** Use FAT32 USB
- **B.** Use HTTP
- **C.** Put VMs on public Wi-Fi
- **D.** SAN (iSCSI/FC) VLAN for VM block LUNs; NAS (SMB/NFS) for shared files

**47.** `[L5 · CCNA]` Why harden small office routers by changing default credentials, disabling WAN admin UI, and updating firmware?

- **A.** Speeds up cable
- **B.** Default passwords + public admin GUIs get botnet-hijacked in minutes
- **C.** Extends Cat6 to 500m
- **D.** Deletes DNS

**48.** `[L5 · CCNA]` How do you verify a subnet allocation plan BEFORE applying it to production switches?

- **A.** Plug in cables and hope
- **B.** Disable gateways
- **C.** Guess subnet masks
- **D.** Verify zero CIDR overlaps in Python `allocate_vlsm` before deploy

**49.** `[L5 · CompTIA-Sec+]` Explain why knowing exact IANA ports accelerates firewall rule auditing and incident response.

- **A.** All apps use port 80
- **B.** Ports only matter in browsers
- **C.** Unusual listening ports (`4444`, `31337`) trigger triage immediately
- **D.** IANA encrypts packets

**50.** `[L5 · Roadmap-Cyber]` Synthesize Volume 2: how do RHCSA Linux systems (`05–06`) and CCNA L1–L3 (`07–08`) form the backbone of cyber defense?

- **A.** Linux skips IP
- **B.** CCNA avoids Linux
- **C.** Only GUI firewalls exist
- **D.** Routers, containers & firewalls build on Linux processes + L3/L4 IPs
