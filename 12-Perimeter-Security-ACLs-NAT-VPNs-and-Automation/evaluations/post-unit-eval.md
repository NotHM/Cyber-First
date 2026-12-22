# Unit 12 Post-Unit Summative Evaluation (Zero Spoilers)

> **Purpose:** Measure mastery after completing all 5 lessons, Bash/Python TDD labs, and Demo Day.

**1.** `[L4]` `evaluate_acl`: R0=`PERMIT ANY->10.60.1/24:443`, R1=`DENY .44->:443`. Packet `.44->10.60.1.10:443`?
- A. DENY rule 1
- B. PERMIT matched_rule_index=0 (Rule 0 shadowed Rule 1!)
- C. Implicit DENY
- D. Error

**2.** `[L3]` What does `evaluate_acl` return when NO rule matches an inbound packet?
- A. PERMIT -1
- B. {'action': 'DENY', 'matched_rule_index': -1}
- C. Forwards via NAT
- D. Raises KeyError

**3.** `[L3]` Rule 0=`PERMIT ANY ANY ANY`, Rule 1=`DENY TCP 203.0.113.9 -> :22`. `detect_shadowed_acl_rules` gives?
- A. `[]`
- B. `[1]` (Rule 1 completely shadowed by Rule 0)
- C. `[0]`
- D. `[0, 1]`

**4.** `[L3]` Both `192.168.1.10:51000` and `.11:51000` call `translate_nat_pat` behind `203.0.113.1`. Result?
- A. Collides
- B. Assigns unique translated ports (`203.0.113.1:10000` vs `:10001`)
- C. Drops `.11`
- D. Requires 2 IPs

**5.** `[L4]` Why does `audit_snmp_config` in `lab.sh` reject configs with `public` or `private` even when SNMPv3 lines also exist?
- A. Stray v1/v2c community strings leave an unauthenticated backdoor open!
- B. v3 needs community `public`
- C. Syntax error
- D. Blocks SSH

**6.** `[L3]` DMZ server needs SSH from `10.50.0.10` ONLY and HTTPS 443 from web. Best ACL order?
- A. Permit 443 any->DMZ; Permit 22 10.50.0.10->DMZ; Implicit Deny all
- B. Permit IP any DMZ first
- C. Permit SSH from any->DMZ
- D. Standard ACL blocking 443

**7. Transfer Prompt:** Summarize one real failure prevented by your verified Unit Lab test suite.
