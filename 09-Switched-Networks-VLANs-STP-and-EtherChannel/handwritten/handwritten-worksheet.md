# Unit 09 Paper-First Handwritten Worksheet (Printable — Zero Spoilers)

> **Name:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ · **Date:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_ · **Course:** ITS/CIS 202A · Year 2 Semester 1  
> **Instructions:** Complete all sections in **pencil/pen without calculators or generative tools**, then verify your answers inside [handwritten_check.py](../../0-student_files/unit-09/handwritten_check.py) via `python3 tools/check_handwritten.py --unit 09`.

---

## Part A — Core Recall & Notation (15 Points)

1. Given priorities SW-A (`24576`, MAC `0011.2233.4455`), SW-B (`4096`, MAC `00aa.bbcc.ddee`), and SW-C (`32768`, MAC `0000.0000.0001`), circle the STP Root Bridge: `______`.  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

2. Which IEEE 802.1Q header size (`_ bytes`) inserts between Source MAC and EtherType to carry a 12-bit VLAN ID (`1–4094`)?  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

3. Can two switch ports both configured as LACP `passive` form an EtherChannel bundle? Write YES or NO and fix one side: `______________`.  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

---

## Part B — Manual Trace / Calculation / Refactoring (25 Points)

4. Given a Router-on-a-Stick interface `Gi0/0`, write the 802.1Q subinterface config lines for VLAN 10 (`10.10.10.1/24`) and Native VLAN 99.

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

5. Draw the two-tag IEEE 802.1Q double-tagging attack packet and prove why changing the trunk Native VLAN away from VLAN 1 (unused blackhole VLAN) defeats it.

```text
Claim / Security Property          | Technical Mechanism & Why It Holds
-----------------------------------|------------------------------------------
                                   |
                                   |
```
