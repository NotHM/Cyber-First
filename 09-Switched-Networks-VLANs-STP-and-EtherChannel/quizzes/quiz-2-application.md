# Unit 09 Quiz 2 — Scenario Application & Troubleshooting (Bloom's L3–L5)

14 applied triage and lab-verification scenarios covering Switched Networks: 802.1Q VLANs, Inter-VLAN Routing, STP & EtherChannel.

---

**1.** `[L3 · CCNA]` Two switches connect over `Gi0/1` with `channel-group 1 mode passive` on BOTH ends. Outcome?

- **A.** VLAN 10 deletes
- **B.** LACP forms at 2Gbps
- **C.** Bundle stays down because neither switch sends LACP PDUs
- **D.** STP turns off

**2.** `[L3 · CCNA]` SW1 (prio 4096, MAC `00aa...`) vs SW2 (prio 24576, MAC `0000...`). `elect_stp_root_bridge` picks?

- **A.** SW1 (lowest priority 4096)
- **B.** SW2 (lowest MAC)
- **C.** Tie broken by IP
- **D.** ValueError

**3.** `[L3 · CCNA]` `audit_trunk_native_vlans` on SW-A `{native:99, [10,20,99]}` vs SW-B `{native:1, [10,20,99]}` gives?

- **A.** healthy=True
- **B.** vlan_mismatch_a=[99]
- **C.** SyntaxError
- **D.** healthy=False, native_match=False

**4.** `[L3 · CCNA]` Which subinterface command assigns VLAN 20 and native trunk behavior properly on a Cisco router?

- **A.** switchport access vlan 20
- **B.** encapsulation dot1q 20
- **C.** ip helper-address
- **D.** encapsulation dot1q 20 native

**5.** `[L4 · CCNA]` ROAS subinterfaces stay down despite clean subinterface configs; parent `Gi0/0` is admin down. Fix?

- **A.** Replace switch
- **B.** Lower STP cost
- **C.** Add static MAC
- **D.** Run `no shutdown` on parent physical interface `Gi0/0`

**6.** `[L3 · CCNA]` Check `{1000,full,[10,20],passive}` + `{1000,full,[10,20],passive}` in `check_etherchannel_compatibility`.

- **A.** BOTH_PASSIVE_NO_NEGOTIATION
- **B.** STATIC_ON_LACP_CONFLICT
- **C.** bundle_up=True
- **D.** SPEED_MISMATCH

**7.** `[L4 · CCNA]` An access switch sends `Po1` traffic, and one member link has `duplex=half` while another has `duplex=full`. Impact?

- **A.** Works normally
- **B.** Halves VLAN ID
- **C.** Member mismatch blocks EtherChannel bundling (`DUPLEX_MISMATCH`)
- **D.** Enables OSPF

**8.** `[L4 · CCNA]` Which command checks `err-disabled` port state after BPDU Guard trips on an edge switch port?

- **A.** show interfaces status / show log
- **B.** ping 127.0.0.1
- **C.** cat /etc/hosts
- **D.** arp -a

**9.** `[L3 · CCNA]` Which Layer 3 switch port config creates a dedicated routed link to a firewall without creating a VLAN?

- **A.** no switchport + ip address <ip> <mask>
- **B.** switchport mode trunk
- **C.** spanning-tree portfast
- **D.** channel-group 1

**10.** `[L4 · CompTIA-Sec+]` Frame carries double 802.1Q tags `[VLAN 1][VLAN 50]` on a VLAN 1 access port. Best defense?

- **A.** Set MTU 9000
- **B.** Disable STP
- **C.** Move trunk Native VLAN from 1 to unused VLAN 999 with explicit tags
- **D.** Delete VLAN 50

**11.** `[L5 · CCNA]` If 4 switches tie at default priority `32768`, why is letting MAC address decide Root dangerous?

- **A.** Routers crash
- **B.** Oldest 100Mbps edge switch has lowest MAC and pulls all campus traffic
- **C.** Fastest switch wins
- **D.** LACP disables

**12.** `[L5 · CCNA]` Why replace Router-on-a-Stick with L3 Switch SVIs between high-traffic server VLANs?

- **A.** L3 SVIs route at multi-Gbps ASIC speed without single-link hairpin
- **B.** Both use software CPU
- **C.** ROAS is faster
- **D.** SVIs disable ACLs

**13.** `[L4 · CCNA]` Why does mixing `mode on` on SW-A with `mode active` on SW-B fail (`STATIC_ON_LACP_CONFLICT`)?

- **A.** Mode on uses 10Mbps
- **B.** Duplicate MAC
- **C.** `mode on` sends no LACP PDUs, stalling the `active` peer cleanly
- **D.** Active blocks IPv6

**14.** `[L5 · CompTIA-Sec+]` Recommend the complete access-port hardening template for workstation jack `Fa0/5` in Finance VLAN 30.

- **A.** switchport mode trunk, native vlan 1
- **B.** no switchport
- **C.** mode access, access vlan 30, nonegotiate, portfast, bpduguard enable
- **D.** channel-group 1 mode passive

---

## Teacher Answer Key & Certification Crosswalk

| Q | Answer | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **C** | L3 | `Cert: CCNA` | SRWE U6 | At least one side must be `active` to initiate LACP. |
| **Q2** | **A** | L3 | `Cert: CCNA` | Domain: Lab | STP compares priority BEFORE MAC address. |
| **Q3** | **D** | L3 | `Cert: CCNA` | Domain: Lab | Mismatching native VLAN flags `native_match=False`. |
| **Q4** | **B** | L3 | `Cert: CCNA` | SRWE U4 | Standard tagged VLAN uses `encapsulation dot1q <vid>`; only the native VLAN uses `native`. |
| **Q5** | **D** | L4 | `Cert: CCNA` | SRWE U4 | Subinterfaces remain down whenever the physical parent port is shut down. |
| **Q6** | **A** | L3 | `Cert: CCNA` | Domain: Lab | Both sides passive yields `BOTH_PASSIVE_NO_NEGOTIATION`. |
| **Q7** | **C** | L4 | `Cert: CCNA` | SRWE U6 | All EtherChannel members require identical speed, duplex, and VLAN config. |
| **Q8** | **A** | L4 | `Cert: CCNA` | SRWE U5 | `show interfaces status` shows `err-disabled` and reason logged in syslog. |
| **Q9** | **A** | L3 | `Cert: CCNA` | SRWE U4 | `no switchport` converts a switchport into a dedicated L3 Routed Port. |
| **Q10** | **C** | L4 | `Cert: CompTIA-Sec+` | VLAN Hopping | Removing user access ports from the Native VLAN stops double-tagging completely. |
| **Q11** | **B** | L5 | `Cert: CCNA` | SRWE U5 | Older hardware carries lower hex OUIs, creating severe core bottlenecks unless priorities are engineered. |
| **Q12** | **A** | L5 | `Cert: CCNA` | SRWE U4 | Hair-pinning high bandwidth across a single ROAS cable halves effective throughput. |
| **Q13** | **C** | L4 | `Cert: CCNA` | SRWE U6 | Static `on` cannot negotiate with dynamic LACP. |
| **Q14** | **C** | L5 | `Cert: CompTIA-Sec+` | SRWE U3/U5 | Combines explicit access mode, DTP disable, fast startup, and rogue switch shutdown. |
