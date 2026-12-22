# Unit 10 Quiz 2 — Scenario Application & Troubleshooting (Bloom's L3–L5)

14 applied triage and lab-verification scenarios covering Dynamic Addressing (DHCP/SLAAC), FHRP, LAN Security & WLANs.

---

**1.** `[L3 · CCNA]` Check `audit_switch_port_hardening` on access port `Fa0/1` with `dhcp_trusted=True`.

- **A.** Err-disabled by HSRP
- **B.** Compliant access port
- **C.** Ignores uplinks
- **D.** Flagged as noncompliant because access port has `dhcp_trusted=True`

**2.** `[L3 · CompTIA-Sec+]` `detect_wireless_threats` sees `CorpWiFi` from BSSID `DE:AD:BE:00:00:01` (`trusted=['AA:BB:CC']`). Output?

- **A.** Ignores SSID
- **B.** Flags WPA3
- **C.** Flags `EVIL_TWIN:DE:AD:BE:00:00:01`
- **D.** Clean AP

**3.** `[L3 · CCNA]` Given R1 `{prio:100, ip:10.0.1.2}` and R2 `{prio:100, ip:10.0.1.9}`, what does `select_hsrp_active_router` return?

- **A.** Load shared 50/50
- **B.** R2 (highest IPv4 tiebreak)
- **C.** None
- **D.** R1

**4.** `[L4 · CCNA]` Clients in VLAN 20 pull `169.254.x.x` when central DHCP sits in VLAN 100. Why?

- **A.** PortFast broken
- **B.** VLAN 20 gateway lacks `ip helper-address` so DHCP Discover drops
- **C.** Switches lack LACP
- **D.** Subnet mask wrong

**5.** `[L4 · CCNA]` After swapping R1 priority from `100` to `150`, R2 (priority `110`) STILL stays Active HSRP gateway! Missing command?

- **A.** ip routing
- **B.** ip helper-address
- **C.** standby 1 preempt on R1
- **D.** no shutdown

**6.** `[L4 · CCNA]` You enable `ip arp inspection vlan 10`, and static-IP printer `10.10.0.50` goes dark. Fix?

- **A.** Disable DAI globally
- **B.** Reboot firewall
- **C.** Set printer access port dhcp_trusted
- **D.** Create static ARP ACL for printer IP->MAC as `arp inspection filter`

**7.** `[L4 · CCNA]` Why must `ip dhcp snooping` be deployed BEFORE activating Dynamic ARP Inspection?

- **A.** DAI compares ARP packets against the DHCP Snooping IP-to-MAC binding table
- **B.** DAI uses DNS
- **C.** DHCP Snooping assigns MACs
- **D.** Port Security breaks

**8.** `[L3 · Shell-Bash]` Which Bash condition passes `audit_wlan_profile` inside `lab.sh`?

- **A.** File contains `WPA2`
- **B.** File contains BOTH exact `security=WPA3-SAE` AND `wps=disabled` lines
- **C.** File has `wps=enabled`
- **D.** Empty profile

**9.** `[L4 · CompTIA-Sec+]` Why does WPA3-SAE defeat offline GPU password cracking of captured Wi-Fi handshakes?

- **A.** WPA3 hides SSIDs only
- **B.** WPA3 removes Wi-Fi encryption
- **C.** SAE gives 1 live guess per handshake, preventing offline brute-forcing
- **D.** WPA3 uses WEP

**10.** `[L3 · CCNA]` With `port-security max 1` (`shutdown`) sticky, someone attaches a hub + 2 extra phones. Result?

- **A.** All 3 work
- **B.** Only phone works
- **C.** DHCP assigns root
- **D.** Second MAC triggers violation -> port shuts down (`err-disabled`)

**11.** `[L5 · CompTIA-Sec+]` Why do enterprise offices deploy `WPA3-Enterprise (802.1X + RADIUS)` instead of sharing one company PSK?

- **A.** Per-user credentials/certs let admins revoke 1 user cleanly anytime
- **B.** 802.1X needs no APs
- **C.** RADIUS hides ports
- **D.** PSK is slower Wi-Fi Mbps

**12.** `[L5 · CCNA]` A NOC switches `HSRP` to `GLBP` on a heavily loaded user floor. What benefit appears?

- **A.** Encrypts DHCP
- **B.** Multiple routers forward client traffic via separate virtual MACs
- **C.** Reduces switch ports
- **D.** Eliminates VLANs

**13.** `[L5 · EC-Council-EHE]` Critique trying to hide a sensitive corp WLAN purely by turning off SSID broadcasting (`Hidden SSID`).

- **A.** Stops Evil Twins
- **B.** Hidden SSIDs use AES-512
- **C.** Client devices probe hidden SSID names in cleartext frames automatically
- **D.** Improves RSSI

**14.** `[L5 · CCNA]` Choose the full edge defense stopping CAM flood, DHCP spoof, ARP MITM & rogue APs.

- **A.** Disable ARP globally
- **B.** Use static hubs
- **C.** Open ports + default VLAN 1 + WEP
- **D.** Port Security + DHCP Snooping + DAI + BPDU Guard + WPA3-SAE/PMF + WLC

---

## Teacher Answer Key & Certification Crosswalk

| Q | Answer | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **D** | L3 | `Cert: CCNA` | Domain: Lab | Access ports must NEVER be trusted for DHCP server replies. |
| **Q2** | **C** | L3 | `Cert: CompTIA-Sec+` | Domain: Lab | Matching corporate SSID from untrusted hardware OUI triggers Evil Twin alert. |
| **Q3** | **B** | L3 | `Cert: CCNA` | Domain: Lab | HSRP ties on equal priority resolve to the highest interface IPv4 address. |
| **Q4** | **B** | L4 | `Cert: CCNA` | SRWE U7 | Broadcasts stop at L3 boundaries unless relayed by `ip helper-address`. |
| **Q5** | **C** | L4 | `Cert: CCNA` | SRWE U9 | Without `preempt`, HSRP does not take over an existing Active gateway. |
| **Q6** | **D** | L4 | `Cert: CCNA` | SRWE U11 | Static hosts never entered DHCP Snooping bindings; whitelist them explicitly in a DAI ARP ACL. |
| **Q7** | **A** | L4 | `Cert: CCNA` | SRWE U11 | Without the snooping table, DAI drops legitimate DHCP clients too. |
| **Q8** | **B** | L3 | `Cert: Shell-Bash` | Domain: Lab | Audits strict wireless profile compliance automatically. |
| **Q9** | **C** | L4 | `Cert: CompTIA-Sec+` | SRWE U12 | Dragonfly PAKE prevents offline passphrase dictionary attacks from passive sniffs. |
| **Q10** | **D** | L3 | `Cert: CCNA` | SRWE U11 | Sticky max=1 restricts each wall jack to a single authorized endpoint MAC. |
| **Q11** | **A** | L5 | `Cert: CompTIA-Sec+` | Architecture | Per-user accountability + instant individual revocation beats shared secrets. |
| **Q12** | **B** | L5 | `Cert: CCNA` | SRWE U9 | GLBP prevents backup gateway bandwidth from sitting idle. |
| **Q13** | **C** | L5 | `Cert: EC-Council-EHE` | SRWE U12 | Security through obscurity leaks SSIDs via active Probe Requests; enforce WPA3-Enterprise + PMF instead. |
| **Q14** | **D** | L5 | `Cert: CCNA` | Architecture | Coordinated L2 controls block every local lateral movement path cleanly. |
