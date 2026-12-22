# Unit 05 Paper-First Handwritten Worksheet (Printable — Zero Spoilers)

> **Name:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ · **Date:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_ · **Course:** ITS/CIS 102 · Year 1 Semester 2  
> **Instructions:** Complete all sections in **pencil/pen without calculators or generative tools**, then verify your answers inside [handwritten_check.py](../../0-student_files/unit-05/handwritten_check.py) via `python3 tools/check_handwritten.py --unit 05`.

---

## Part A — Core Recall & Notation (15 Points)

1. Name the root-only Linux file storing salted password hashes (`________`) vs. world-readable account metadata (`________`).  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

2. Which elliptic-curve SSH key algorithm (`________`) should replace legacy 1024-bit RSA keys?  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

3. Which group grants default `sudo` admin privilege on Red Hat Enterprise Linux (`______`) vs. Debian/Ubuntu (`____`)?  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

---

## Part B — Manual Trace / Calculation / Refactoring (25 Points)

4. Given `/etc/passwd` line `ops:x:1001:1001:Ops Admin:/home/ops:/bin/bash`, label fields `$1`..`$7` and write the `awk` filter listing only UID >= 1000 interactive users.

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

5. Write a 2-column rationale proving why disabling `PermitRootLogin` and enforcing `sudo` beats shared `root` logins for accountability and least privilege.

```text
Claim / Security Property          | Technical Mechanism & Why It Holds
-----------------------------------|------------------------------------------
                                   |
                                   |
```
