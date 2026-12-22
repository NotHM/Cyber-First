# Unit 08 Paper-First Handwritten Worksheet (Printable — Zero Spoilers)

> **Name:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ · **Date:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_ · **Course:** ITS/CIS 102 · Year 1 Semester 2  
> **Instructions:** Complete all sections in **pencil/pen without calculators or generative tools**, then verify your answers inside [handwritten_check.py](../../0-student_files/unit-08/handwritten_check.py) via `python3 tools/check_handwritten.py --unit 08`.

---

## Part A — Core Recall & Notation (15 Points)

1. For `192.168.10.99/26`, compute by hand: **Network ID**, **First Usable**, **Last Usable**, **Broadcast**, and **Usable Hosts** (`____`).  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

2. What IPv4 link-local prefix (`____________`) do Windows/macOS assign themselves when DHCP fails (`APIPA`)?  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

3. Write the 3-step TCP connection establishment handshake sequence (`_____ -> _________ -> _____`).  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

---

## Part B — Manual Trace / Calculation / Refactoring (25 Points)

4. Given `H_usable = 2^(32 - prefix) - 2`, compute usable hosts for `/24` (`____`), `/26` (`____`), `/27` (`____`), and `/30` (`____`), and explain `/31` RFC 3021.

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

5. Allocate non-overlapping VLSM subnets inside `10.20.0.0/24` for `LAN_A (100 hosts)`, `LAN_B (25 hosts)`, and `WAN (2 hosts)`, justifying in 2 columns why you MUST allocate largest host count first.

```text
Claim / Security Property          | Technical Mechanism & Why It Holds
-----------------------------------|------------------------------------------
                                   |
                                   |
```
