# Unit 01 Paper-First Handwritten Worksheet (Printable — Zero Spoilers)

> **Name:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ · **Date:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_ · **Course:** ITS/CIS 101 · Year 1 Semester 1  
> **Instructions:** Complete all sections in **pencil/pen without calculators or generative tools**, then verify your answers inside [handwritten_check.py](../../0-student_files/unit-01/handwritten_check.py) via `python3 tools/check_handwritten.py --unit 01`.

---

## Part A — Core Recall & Notation (15 Points)

1. Convert decimal `198` into binary (`0b________`) and hexadecimal (`0x____`) showing 8-bit place weights (`128 64 32 16 8 4 2 1`).  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

2. A workstation draws `65W` CPU + `200W` GPU + `55W` motherboard/RAM + `40W` drives (`360W` continuous). Compute recommended PSU wattage with `1.25x` (+25%) headroom.  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

3. You install `4 × 4 TB` drives in **RAID 5**. Compute usable capacity in TB and maximum simultaneous drive failures survived.  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

---

## Part B — Manual Trace / Calculation / Refactoring (25 Points)

4. Starting from `P_psu = P_draw * headroom`, algebraically solve for maximum continuous draw `P_draw = ______________` and evaluate for a `750W` PSU with `1.25` headroom.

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

5. Write a 2-column justification proving why a swollen lithium-ion laptop battery and a sealed PSU require two distinct safety protocols (EPA thermal-runaway containment vs. OSHA high-voltage capacitor lockout).

```text
Claim / Security Property          | Technical Mechanism & Why It Holds
-----------------------------------|------------------------------------------
                                   |
                                   |
```
