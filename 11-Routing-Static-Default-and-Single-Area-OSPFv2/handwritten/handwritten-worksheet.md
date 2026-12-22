# Unit 11 Paper-First Handwritten Worksheet (Printable — Zero Spoilers)

> **Name:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ · **Date:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_ · **Course:** ITS/CIS 202A · Year 2 Semester 1  
> **Instructions:** Complete all sections in **pencil/pen without calculators or generative tools**, then verify your answers inside [handwritten_check.py](../../0-student_files/unit-11/handwritten_check.py) via `python3 tools/check_handwritten.py --unit 11`.

---

## Part A — Core Recall & Notation (15 Points)

1. Given routes `10.10.0.0/16` (AD 1), `10.10.1.0/24` (AD 110), and `10.10.1.64/26` (AD 120), which route forwards packet `10.10.1.70`? (`_______________`)  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

2. Fill in default Cisco Administrative Distances: Connected (`_`), Static (`_`), OSPF (`___`), eBGP (`__`).  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

3. Which OSPF reference-bandwidth cost results on a 10 Gbps (`10,000 Mbps`) trunk under default `100 Mbps` (`auto-cost`) vs `100000` (`100 Gbps`)?  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

---

## Part B — Manual Trace / Calculation / Refactoring (25 Points)

4. Given a primary default route (`AD=1`) and backup LTE static default (`AD=10`), write both Cisco IOS `ip route` commands including floating failover.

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

5. Run Dijkstra SPF by hand on a 4-node triangle (`R1-R2:10`, `R1-R3:1`, `R3-R2:2`) and prove why `R1` selects `R1->R3->R2 (cost 3)` over direct `R1-R2 (cost 10)`.

```text
Claim / Security Property          | Technical Mechanism & Why It Holds
-----------------------------------|------------------------------------------
                                   |
                                   |
```
