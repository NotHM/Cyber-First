# Unit 02 Paper-First Handwritten Worksheet (Printable — Zero Spoilers)

> **Name:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ · **Date:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_ · **Course:** ITS/CIS 101 · Year 1 Semester 1  
> **Instructions:** Complete all sections in **pencil/pen without calculators or generative tools**, then verify your answers inside [handwritten_check.py](../../0-student_files/unit-02/handwritten_check.py) via `python3 tools/check_handwritten.py --unit 02`.

---

## Part A — Core Recall & Notation (15 Points)

1. A Type-1 ESXi host has `64 GB` RAM and reserves `4 GB` for hypervisor overhead. Compute usable guest RAM (`____ GB`) and how many `8 GB` VMs fit cleanly.  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

2. State the **3-2-1 Backup Rule** numbers (`copies`, `distinct media`, `offsite copies`).  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

3. Can proprietary closed-source software legally bundle a `GPL-3.0` library without disclosing source code? Circle `True` or `False` and explain why.  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

---

## Part B — Manual Trace / Calculation / Refactoring (25 Points)

4. Given `R_host = R_reserve + N_vms * R_vm`, solve algebraically for `N_vms = ________________________` (integer floor).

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

5. Write a 2-column rationale proving why SQLite queries MUST use parameterized `?` placeholders instead of Python f-string interpolation when auditing host patch levels.

```text
Claim / Security Property          | Technical Mechanism & Why It Holds
-----------------------------------|------------------------------------------
                                   |
                                   |
```
