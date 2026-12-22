# Unit 12 Paper-First Handwritten Worksheet (Printable — Zero Spoilers)

> **Name:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ · **Date:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_ · **Course:** ITS/CIS 202A · Year 2 Semester 1  
> **Instructions:** Complete all sections in **pencil/pen without calculators or generative tools**, then verify your answers inside [handwritten_check.py](../../0-student_files/unit-12/handwritten_check.py) via `python3 tools/check_handwritten.py --unit 12`.

---

## Part A — Core Recall & Notation (15 Points)

1. Trace Extended ACL rule order: Rule 0=`PERMIT ANY -> 10.60.1.0/24:443`, Rule 1=`DENY 198.51.100.44 -> 10.60.1.0/24:443`. Packet from `198.51.100.44` to `10.60.1.10:443` is `________`.  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

2. Where do Standard ACLs (`src IP only`) go (`____________________`) vs. Extended ACLs (`______________________`)?  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

3. Which SNMP version provides BOTH authentication AND encryption (`authPriv`) instead of cleartext community strings? (`______`)  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

---

## Part B — Manual Trace / Calculation / Refactoring (25 Points)

4. Given a border NAT router translating internal hosts `192.168.10.x` behind ONE public IP `203.0.113.5`, explain how `PAT (NAT Overload)` tracks 500 concurrent browser sessions.

```text
+-----------------------------------------------------------------------------+
|  Write your step-by-step paper calculation, config block, or pipeline trace |
|  here before entering values into handwritten_check.py:                     |
|                                                                             |
|                                                                             |
|                                                                             |
+-----------------------------------------------------------------------------+
```

---

## Part C — Defense & Engineering Rationale (10 Points)

5. Explain the difference between **IPsec ESP (Protocol 50)** vs **AH (Protocol 51)** and prove why modern site-to-site VPNs choose ESP Tunnel Mode across public ISPs.

```text
Claim / Security Property          | Technical Mechanism & Why It Holds
-----------------------------------|------------------------------------------
                                   |
                                   |
```
