# Unit 12 Quiz 2 — Scenario Application & Troubleshooting (Bloom's L3–L5)

14 applied triage and lab-verification scenarios covering Perimeter Security: DMZ, IPv4 ACLs, NAT/PAT, VPN/IPsec, QoS & REST Automation.

---

**1.** `[L4 · CCNA]` `evaluate_acl`: R0=`PERMIT ANY->10.60.1/24:443`, R1=`DENY .44->:443`. Packet `.44->10.60.1.10:443`?

- **A.** Implicit DENY
- **B.** Error
- **C.** PERMIT matched_rule_index=0 (Rule 0 shadowed Rule 1!)
- **D.** DENY rule 1

**2.** `[L3 · CCNA]` What does `evaluate_acl` return when NO rule matches an inbound packet?

- **A.** PERMIT -1
- **B.** Forwards via NAT
- **C.** Raises KeyError
- **D.** {'action': 'DENY', 'matched_rule_index': -1}

**3.** `[L3 · CompTIA-Sec+]` Rule 0=`PERMIT ANY ANY ANY`, Rule 1=`DENY TCP 203.0.113.9 -> :22`. `detect_shadowed_acl_rules` gives?

- **A.** `[1]` (Rule 1 completely shadowed by Rule 0)
- **B.** `[0, 1]`
- **C.** `[]`
- **D.** `[0]`

**4.** `[L3 · CCNA]` Both `192.168.1.10:51000` and `.11:51000` call `translate_nat_pat` behind `203.0.113.1`. Result?

- **A.** Collides
- **B.** Requires 2 IPs
- **C.** Drops `.11`
- **D.** Assigns unique translated ports (`203.0.113.1:10000` vs `:10001`)

**5.** `[L4 · CompTIA-Sec+]` Why does `audit_snmp_config` in `lab.sh` reject configs with `public` or `private` even when SNMPv3 lines also exist?

- **A.** v3 needs community `public`
- **B.** Blocks SSH
- **C.** Stray v1/v2c community strings leave an unauthenticated backdoor open!
- **D.** Syntax error

**6.** `[L3 · CompTIA-Sec+]` DMZ server needs SSH from `10.50.0.10` ONLY and HTTPS 443 from web. Best ACL order?

- **A.** Standard ACL blocking 443
- **B.** Permit 443 any->DMZ; Permit 22 10.50.0.10->DMZ; Implicit Deny all
- **C.** Permit IP any DMZ first
- **D.** Permit SSH from any->DMZ

**7.** `[L4 · CCNA]` NAT rules exist yet `show ip nat translations` stays empty and external traffic breaks. Diagnose!

- **A.** Forgot OSPF RefBW
- **B.** DHCP expired
- **C.** Missing PortFast
- **D.** Forgot `ip nat inside` on LAN port and `ip nat outside` on WAN ISP port

**8.** `[L4 · CCNA]` Why do modern SD-WAN / remote branch deployments pair **NAT-T (`UDP 4500`)** alongside **IKEv2 (`UDP 500`)**?

- **A.** Stops OSPF
- **B.** Wraps portless ESP inside UDP 4500 so VPN tunnels traverse PAT routers
- **C.** Doubles throughput
- **D.** Replaces TLS

**9.** `[L4 · Roadmap-Cyber]` Why does `NetFlow` detect quiet slow data exfiltration that firewall ACLs MISS?

- **A.** NetFlow decrypts AES-256
- **B.** Syslog logs payloads
- **C.** Logs aggregate byte volumes over allowed HTTPS 443 exposing uploads!
- **D.** ACLs block DNS

**10.** `[L4 · CCNA]` Compare an automated REST API `GET` poll returning HTTP `401 Unauthorized` vs `403 Forbidden` against an SDN controller.

- **A.** `401` = invalid/missing auth token; `403` = valid user lacks permission
- **B.** Both mean timeout
- **C.** Identical codes
- **D.** 401 means link down

**11.** `[L5 · CompTIA-Sec+]` Design DMZ + ACL + NAT topology separating public Web and private customer SQL DB.

- **A.** Put SQL server on public ISP IP directly
- **B.** Enable Telnet + SNMP public on firewall
- **C.** Bridge DMZ and Internal into VLAN 1
- **D.** Web in DMZ (Static NAT, 443 only); SQL in Internal accepting Web IP

**12.** `[L5 · CCNA]` Why prefer declarative REST/Ansible automation over fragile Bash `ssh expect` scripts?

- **A.** REST cannot use HTTPS
- **B.** Ansible requires Telnet
- **C.** Expect runs faster
- **D.** Declarative APIs enforce state idempotently without CLI scraping bugs

**13.** `[L5 · CCNA]` Evaluate why running VoIP calls over an un-prioritized WAN VPN alongside cloud backups produces robotic choppy audio.

- **A.** VPN breaks UDP
- **B.** NAT deletes voice
- **C.** Bulk TCP fills queues spiking jitter until QoS DSCP EF + LLQ runs
- **D.** Audio needs TCP

**14.** `[L5 · Roadmap-Cyber]` How do ACL shadow checks, SNMPv3 audits & REST tests operationalize NetDevSecOps?

- **A.** Replaces physical cables
- **B.** Slows down changes permanently
- **C.** Verifies policy-as-code pre-deploy blocking ACL holes & v2c leaks!
- **D.** Only works offline

---

## Teacher Answer Key & Certification Crosswalk

| Q | Answer | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **C** | L4 | `Cert: CCNA` | Domain: Lab | First-match stops at Rule 0 before ever evaluating Rule 1. |
| **Q2** | **D** | L3 | `Cert: CCNA` | Domain: Lab | Models Cisco's invisible implicit `deny any` at end of every ACL. |
| **Q3** | **A** | L3 | `Cert: CompTIA-Sec+` | Domain: Lab | Catches dead-code firewall rules masked by early `ANY` permits. |
| **Q4** | **D** | L3 | `Cert: CCNA` | Domain: Lab | PAT distinguishes concurrent private hosts using unique mapped public ports. |
| **Q5** | **C** | L4 | `Cert: CompTIA-Sec+` | Domain: Lab | Dual-mode configs keep legacy holes alive unless explicitly stripped. |
| **Q6** | **B** | L3 | `Cert: CompTIA-Sec+` | ENSA U5 | Least-privilege perimeter filtering scopes management ports to internal jump IPs only. |
| **Q7** | **D** | L4 | `Cert: CCNA` | ENSA U6 | NAT translates only flows crossing explicitly tagged `inside` -> `outside` boundaries. |
| **Q8** | **B** | L4 | `Cert: CCNA` | ENSA U8 | PAT needs Layer 4 UDP ports to multiplex encrypted ESP flows. |
| **Q9** | **C** | L4 | `Cert: Roadmap-Cyber` | Telemetry | Behavioral flow metadata catches abuse over authorized ports. |
| **Q10** | **A** | L4 | `Cert: CCNA` | ENSA U14 | Accurate HTTP error classification speeds API script debugging. |
| **Q11** | **D** | L5 | `Cert: CompTIA-Sec+` | Architecture | Defense-in-depth multi-zone firewalling ensures web compromise cannot reach DB directly. |
| **Q12** | **D** | L5 | `Cert: CCNA` | Automation | Idempotent declarative APIs prevent partial half-applied outage states. |
| **Q13** | **C** | L5 | `Cert: CCNA` | ENSA U9 | QoS guarantees low-jitter priority lanes without starving bulk traffic. |
| **Q14** | **C** | L5 | `Cert: Roadmap-Cyber` | NetDevSecOps | Automated pre-commit verification catches perimeter vulnerabilities before traffic hits the wire. |
