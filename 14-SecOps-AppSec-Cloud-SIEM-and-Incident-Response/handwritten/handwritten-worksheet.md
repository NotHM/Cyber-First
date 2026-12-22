# Unit 14 Paper-First Handwritten Worksheet (Printable — Zero Spoilers)

> **Name:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ · **Date:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_ · **Course:** ITS/CIS 202B · Year 2 Semester 2  
> **Instructions:** Complete all sections in **pencil/pen without calculators or generative tools**, then verify your answers inside [handwritten_check.py](../../0-student_files/unit-14/handwritten_check.py) via `python3 tools/check_handwritten.py --unit 14`.

---

## Part A — Core Recall & Notation (15 Points)

1. List the **6 PICERL** Incident Response phases in order (`___________ - ______________ - ___________ - ___________ - ________ - _______________`).  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

2. Order Forensic Volatility from most volatile to least: (`_____ / ___`, `____________`, `________ / ___`, `_______`).  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

3. Which OWASP defense stops SQL Injection permanently even against crafted quotes? (`______________________`)  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

---

## Part B — Manual Trace / Calculation / Refactoring (25 Points)

4. Given `Z = (x - mean) / std_dev`, compute Z-score for `bytes_out = 220` when baseline `mean = 100` and `std_dev = 20` (`Z = ___`).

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

5. Why does `os.path.realpath` canonicalization BEFORE checking `target.startswith(root + os.sep)` defeat `../uploads-evil/secret.txt` sibling-prefix bypasses?

```text
Claim / Security Property          | Technical Mechanism & Why It Holds
-----------------------------------|------------------------------------------
                                   |
                                   |
```
