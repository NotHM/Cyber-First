# Unit 07 Quiz 2 — Scenario Application & Troubleshooting (Bloom's L3–L5)

14 applied triage and lab-verification scenarios covering Network Models, Physical Media, Ethernet Switching & ARP/ND.

---

**1.** `[L3 · CCNA]` A campus warehouse sits 320 meters away across electrical switchgear. Which cable must you specify?

- **A.** Multi-Mode Fiber (MMF)
- **B.** Cat6a UTP
- **C.** Cat5
- **D.** USB-C

**2.** `[L3 · CCNA]` Compute redundant links required for a 6-router full mesh (`n*(n-1)/2`).

- **A.** 18
- **B.** 15
- **C.** 12
- **D.** 30

**3.** `[L3 · CCNA]` Host A (`Gi0/1`) sends to unknown MAC `BB:BB`; B replies from `Gi0/2`. Switch actions?

- **A.** ROUTE then DROP
- **B.** FLOOD_EXCEPT:Gi0/1 then FORWARD:Gi0/1
- **C.** DROP then FLOOD
- **D.** FORWARD:Gi0/2 then DROP

**4.** `[L3 · Shell-Bash]` What does `extract_mac_oui('aa:1b:2c:99:88:77')` return?

- **A.** AA1B
- **B.** 99:88:77
- **C.** AA:1B:2C
- **D.** aa:1b:2c

**5.** `[L4 · CompTIA-Sec+]` Inspect ARP table: `10.0.0.1 -> 00:11:22:33:44:55` and `10.0.0.1 -> DE:AD:BE:EF:00:01`. What attack is active?

- **A.** RAID failure
- **B.** SQL Injection
- **C.** DDoS flood
- **D.** ARP Cache Poisoning / MITM

**6.** `[L4 · CCNA]` Why did `simulate_cam_switch` output `DROP_SAME_PORT:Gi0/1` when src & dst MACs both live on `Gi0/1`?

- **A.** MAC is broadcast
- **B.** Destination shares the same `Gi0/1` segment, avoiding duplicate echoes
- **C.** CRC error
- **D.** Switch crashed

**7.** `[L4 · CCNA]` A workstation link shows high late collisions and 10% packet loss at 100 Mbps while switch reads full-duplex. Cause?

- **A.** SELinux Enforcing
- **B.** Duplex mismatch (PC half-duplex vs switch full-duplex)
- **C.** Wrong IPv6 prefix
- **D.** Bad DNS server

**8.** `[L4 · CCNA]` Why do fiber optics completely resist EMI near elevators and high-voltage conduits?

- **A.** Fiber runs at 1000V
- **B.** Fiber uses UDP
- **C.** Fiber uses photons in glass, immune to electromagnetic interference
- **D.** Fiber uses thicker copper

**9.** `[L4 · CCNA]` In `map_osi_layer`, why do Layers 5, 6, and 7 all map to TCP/IP `Application`?

- **A.** TCP/IP merges OSI Session & Presentation into the Application layer
- **B.** TCP/IP drops encryption
- **C.** Switches handle L6
- **D.** Layers 5-7 are unused

**10.** `[L4 · CCNA]` A technician plugs two buildings 2,500 meters apart using Multi-Mode Fiber and sees zero link light. Fix?

- **A.** Swap optics/cabling to Single-Mode Fiber (SMF) rated for > 2 km
- **B.** Switch to Cat6
- **C.** Run ARP
- **D.** Change hostname

**11.** `[L5 · CCNA]` Defend placing `service password-encryption` + `enable secret` + `transport input ssh` in basic switch configs.

- **A.** Doubles UTP distance
- **B.** Disables CAM table
- **C.** Speeds up switching ASICs
- **D.** Stops cleartext passwords in `running-config` and Telnet sniffing

**12.** `[L5 · CCNA]` Compare Ethernet broadcast flooding when 500 PCs sit on one flat hub/switch vs segmented VLANs.

- **A.** Flat domains block ARP
- **B.** VLANs remove MACs
- **C.** Flat LAN floods every ARP/DHCP broadcast to all 500 hosts constantly
- **D.** Hubs isolate broadcasts

**13.** `[L5 · CompTIA-Sec+]` Why can an attacker on an unprotected access switch port eavesdrop on the entire VLAN using ARP spoofing?

- **A.** Switches encrypt ARP
- **B.** Ethernet uses L3 routers only
- **C.** CAT6 leaks photons
- **D.** Switches accept forged ARP claims blindly unless DAI is enabled

**14.** `[L5 · Roadmap-Cyber]` Evaluate `analyze_l2_segment` combining cable check, CAM floods, and ARP conflicts into one telemetry script.

- **A.** Compiles C++
- **B.** Correlates physical link state, CAM learning, and ARP spoofing fast
- **C.** Replaces hardware switches
- **D.** Routes BGP

---

## Teacher Answer Key & Certification Crosswalk

| Q | Answer | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **A** | L3 | `Cert: CCNA` | ITN U4 | Exceeds 100 m UTP limit and fiber is immune to electrical EMI. |
| **Q2** | **B** | L3 | `Cert: CCNA` | ITN U1 | 6 * 5 / 2 = 15 bidirectional links. |
| **Q3** | **B** | L3 | `Cert: CCNA` | ITN U7 | First frame floods and learns A on Gi0/1; reply forwards straight to Gi0/1. |
| **Q4** | **C** | L3 | `Cert: Shell-Bash` | Domain: Lab | Extracts first 3 colon octets uppercase. |
| **Q5** | **D** | L4 | `Cert: CompTIA-Sec+` | L2 Threats | Two distinct MACs claiming the same IP signals ARP spoofing. |
| **Q6** | **B** | L4 | `Cert: CCNA` | ITN U7 | Switches filter frames whose destination already sits on the ingress segment. |
| **Q7** | **B** | L4 | `Cert: CCNA` | ITN U4 | Mismatched duplex breaks CSMA/CD assumptions and triggers late collisions. |
| **Q8** | **C** | L4 | `Cert: CCNA` | ITN U4 | Photons are immune to electromagnetic interference. |
| **Q9** | **A** | L4 | `Cert: CCNA` | ITN U3 | TCP/IP merges OSI top 3 layers cleanly. |
| **Q10** | **A** | L4 | `Cert: CCNA` | ITN U4 | 2.5 km exceeds MMF modal dispersion limit (~550 m); SMF handles long spans. |
| **Q11** | **D** | L5 | `Cert: CCNA` | ITN U2 | Secures CLI management planes against credential sniffing and config leakage. |
| **Q12** | **C** | L5 | `Cert: CCNA` | ITN U7 | Bounding broadcast domains keeps L2 noise small and improves security. |
| **Q13** | **D** | L5 | `Cert: CompTIA-Sec+` | L2 Defense | Unverified ARP allows silent traffic redirection inside the broadcast domain. |
| **Q14** | **B** | L5 | `Cert: Roadmap-Cyber` | Automation | Multi-layer correlation catches both physical faults and L2 attacks. |
