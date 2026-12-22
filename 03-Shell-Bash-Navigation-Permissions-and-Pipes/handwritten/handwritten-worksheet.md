# Unit 03 Paper-First Handwritten Worksheet (Printable — Zero Spoilers)

> **Name:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ · **Date:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_ · **Course:** ITS/CIS 101 · Year 1 Semester 1  
> **Instructions:** Complete all sections in **pencil/pen without calculators or generative tools**, then verify your answers inside [handwritten_check.py](../../0-student_files/unit-03/handwritten_check.py) via `python3 tools/check_handwritten.py --unit 03`.

---

## Part A — Core Recall & Notation (15 Points)

1. Convert `-rwxr-x---` into 4-digit octal (`____`) and `drwxrwxrwt` into 4-digit octal (`____`).  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

2. A file owned by `alice:devs` has mode `0040`. Can `alice` read it? Answer `True` or `False` and state why.  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

3. Trace the pipeline: `grep AUTH_FAIL auth.log | awk '{print $3}' | sort | uniq -c | sort -nr` — explain what each of the 5 stages outputs.  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

---

## Part B — Manual Trace / Calculation / Refactoring (25 Points)

4. Given a default file creation mask `0666` and `umask = 027`, compute the exact octal permissions of a newly created file (`______`) and verify `0o666 & ~umask`.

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

5. Write a 2-column proof distinguishing **hard links** (`ln`) from **symbolic/soft links** (`ln -s`) when the original file is deleted or moved across filesystems.

```text
Claim / Security Property          | Technical Mechanism & Why It Holds
-----------------------------------|------------------------------------------
                                   |
                                   |
```
