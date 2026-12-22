# Unit 10 Summative 50-Question Mastery Exam — Teacher Answer Key

- **Unit:** `10-Dynamic-Addressing-LAN-Security-and-WLANs`
- **Certification Alignment:** `50/50` items (`100% >= 75%` required) aligned to `CCNA, CompTIA-Sec+, Roadmap-Cyber`
- **Bloom's Distribution:** L1 Remember (`10`) · L2 Understand (`10`) · L3 Apply (`10`) · L4 Analyze (`10`) · L5 Evaluate/Create (`10`)

| Q | Correct | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **D** | L1 | `Cert: CCNA` | SRWE U7 | Server listens UDP 67; client receives UDP 68. |
| **Q2** | **D** | L1 | `Cert: CompTIA-A+` | SRWE U7 | Automatic Private IP Addressing activates when DHCP times out. |
| **Q3** | **B** | L1 | `Cert: CCNA` | SRWE U7 | The 4-packet DHCPv4 lease sequence. |
| **Q4** | **C** | L1 | `Cert: CCNA` | SRWE U9 | Hot Standby Router Protocol provides Cisco FHRP redundancy. |
| **Q5** | **B** | L1 | `Cert: CCNA` | SRWE U11 | Port Security binds/limits allowed MACs per port. |
| **Q6** | **D** | L1 | `Cert: CCNA` | SRWE U11 | Trusted DHCP Acks populate this table for DAI. |
| **Q7** | **C** | L1 | `Cert: CompTIA-Sec+` | SRWE U12 | WPA3 replaces legacy PSK with Dragonfly SAE. |
| **Q8** | **C** | L1 | `Cert: CCNA` | SRWE U12 | CAPWAP runs over UDP 5246 (control) and 5247 (data). |
| **Q9** | **D** | L1 | `Cert: CCNA` | SRWE U12 | Adjacent 2.4 GHz channels overlap 20–22 MHz; 1/6/11 stay clean. |
| **Q10** | **A** | L1 | `Cert: EC-Council-EHE` | SRWE U10 | Evil Twin impersonates trusted wireless SSIDs. |
| **Q11** | **C** | L2 | `Cert: CCNA` | SRWE U7 | Avoids running separate DHCP daemons inside every subnet. |
| **Q12** | **C** | L2 | `Cert: CCNA` | SRWE U8 | Enterprises needing central lease logging choose Stateful DHCPv6. |
| **Q13** | **D** | L2 | `Cert: CCNA` | SRWE U9 | Host default gateway MAC/IP stays unchanged during failover. |
| **Q14** | **A** | L2 | `Cert: CompTIA-Sec+` | SRWE U10 | Turns a switched unicast segment into a sniffable hub. |
| **Q15** | **A** | L2 | `Cert: CCNA` | SRWE U11 | Stops DHCP Spoofing and pairs with rate-limit against Starvation. |
| **Q16** | **A** | L2 | `Cert: CompTIA-Sec+` | SRWE U11 | Blocks attackers claiming to own the gateway IP. |
| **Q17** | **C** | L2 | `Cert: CompTIA-Sec+` | SRWE U12 | Enterprise scales revocation and blocks shared password leaks. |
| **Q18** | **B** | L2 | `Cert: CCNA` | SRWE U12 | Stops forged unauthenticated deauth floods. |
| **Q19** | **A** | L2 | `Cert: CCNA` | SRWE U11 | Balances security logging with operational availability. |
| **Q20** | **C** | L2 | `Cert: CCNA` | SRWE U12 | Centralized WLC simplifies large multi-floor Wi-Fi ops. |
| **Q21** | **B** | L3 | `Cert: CCNA` | SRWE U9 | Configures VIP, priority > default 100, and preemption. |
| **Q22** | **B** | L3 | `Cert: CCNA` | SRWE U7 | Prevent IP conflicts before defining network pool. |
| **Q23** | **C** | L3 | `Cert: CCNA` | SRWE U11 | Applies per-port L2 MAC whitelist and logging. |
| **Q24** | **D** | L3 | `Cert: CCNA` | SRWE U11 | Requires DHCP Snooping enabled on VLANs 10,20 first. |
| **Q25** | **D** | L3 | `Cert: CCNA` | Domain: Lab | Trusted OUI + WPA3-SAE + wps=False passes cleanly. |
| **Q26** | **B** | L3 | `Cert: CCNA` | Domain: Lab | Every access port requires Port Security + BPDU Guard + dhcp_trusted=False. |
| **Q27** | **A** | L3 | `Cert: CCNA` | SRWE U11 | Rate-limiting DHCP requests per second blocks starvation floods. |
| **Q28** | **C** | L3 | `Cert: CCNA` | SRWE U8/U11 | IPv6 RA Guard is the IPv6 counterpart to DHCP Snooping. |
| **Q29** | **D** | L3 | `Cert: CCNA` | Domain: Lab | Priority outranks IP address during HSRP election. |
| **Q30** | **B** | L3 | `Cert: CompTIA-Sec+` | SRWE U12 | Supplicant (laptop) -> Authenticator (AP/Switch) -> Auth Server (RADIUS). |
| **Q31** | **D** | L4 | `Cert: CompTIA-Sec+` | SRWE U10/U11 | Classical DHCP Spoofing MITM attack. |
| **Q32** | **A** | L4 | `Cert: CCNA` | SRWE U11 | Leaving the uplink untrusted drops legitimate DHCP server Offers! |
| **Q33** | **B** | L4 | `Cert: CCNA` | SRWE U12 | Alternating 1/6/11 eliminates co-channel interference cleanly. |
| **Q34** | **D** | L4 | `Cert: CompTIA-Sec+` | Domain: Lab | Approved hardware running downgraded security creates an exposed entry point. |
| **Q35** | **B** | L4 | `Cert: EC-Council-EHE` | SRWE U10 | DAI kills unsolicited forged ARP claims at the switch port. |
| **Q36** | **C** | L4 | `Cert: CompTIA-Sec+` | SRWE U11 | Blocks unauthorized MACs, BPDUs, and NAT DHCP replies simultaneously. |
| **Q37** | **D** | L4 | `Cert: CCNA` | Architecture | Always base serious access control on 802.1X identity rather than plain MAC allowlists. |
| **Q38** | **C** | L4 | `Cert: CCNA` | SRWE U8 | Routers do not advertise RA prefixes for SLAAC unless `ipv6 unicast-routing` runs. |
| **Q39** | **D** | L4 | `Cert: CCNA` | SRWE U9 | Interface tracking aligns L3 failover with real upstream reachability. |
| **Q40** | **D** | L4 | `Cert: EC-Council-EHE` | SRWE U12 | Client OS GPO/MDM profiles should lock SSIDs strictly to enterprise 802.1X certs. |
| **Q41** | **B** | L5 | `Cert: CCNA` | Architecture | Eliminates L2 MITM, gateway SPoF, and wireless credential theft simultaneously. |
| **Q42** | **D** | L5 | `Cert: CCNA` | Domain: Lab | Port-role-aware policy prevents self-inflicted outages while locking down user edges. |
| **Q43** | **C** | L5 | `Cert: CompTIA-Sec+` | Architecture | Select authentication scale matched to identity lifecycle. |
| **Q44** | **A** | L5 | `Cert: CompTIA-Sec+` | Hardening | Legacy IoT devices lacking 802.1X require strict network microsegmentation. |
| **Q45** | **B** | L5 | `Cert: CCNA` | SRWE U9 | Prevents blackholing packets before upper-layer routing tables finish converging. |
| **Q46** | **C** | L5 | `Cert: Roadmap-Cyber` | Continuous Compliance | Automated config/beacon audits catch unauthorized WPS or WEP rollbacks within minutes. |
| **Q47** | **D** | L5 | `Cert: EC-Council-EHE` | Incident Response | Certificate validation failure is a textbook Evil Twin indicator. |
| **Q48** | **A** | L5 | `Cert: CCNA` | Dual-Stack Security | Unsecured IPv6 gives attackers a silent MITM channel on default dual-stack OSes. |
| **Q49** | **C** | L5 | `Cert: CompTIA-Sec+` | Segmentation | Trust-boundary alignment simplifies firewall policy and limits breach blast radius. |
| **Q50** | **A** | L5 | `Cert: CCNA` | Architecture | Hardened L2 access fabric is the prerequisite for trustworthy L3 routing and monitoring. |
