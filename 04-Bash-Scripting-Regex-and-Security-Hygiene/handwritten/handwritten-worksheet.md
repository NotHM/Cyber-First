# Unit 04 Paper-First Handwritten Worksheet (Printable — Zero Spoilers)

> **Name:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ · **Date:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_ · **Course:** ITS/CIS 101 · Year 1 Semester 1  
> **Instructions:** Complete all sections in **pencil/pen without calculators or generative tools**, then verify your answers inside [handwritten_check.py](../../0-student_files/unit-04/handwritten_check.py) via `python3 tools/check_handwritten.py --unit 04`.

---

## Part A — Core Recall & Notation (15 Points)

1. What special Bash variable holds the exit code of the immediately preceding command? (`____`)  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

2. Write the exact 3-flag strict safety directive that stops scripts on command errors, unset variables, and pipe failures: `____________________`.  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

3. Write an Extended Regular Expression (ERE) matching a CVE identifier like `CVE-2024-3094` (`____________________`).  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

---

## Part B — Manual Trace / Calculation / Refactoring (25 Points)

4. Refactor this dangerous snippet into strict, quoted Bash: `for f in $(ls $DIR); do rm $DIR/$f; done` -> write safe glob loop handling filenames with spaces.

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

5. Write a 2-column analysis mapping three real incidents (`stolen database backup`, `altered SHA-256 checksum`, `flooded web server`) to the **CIA Triad** and justifying why password length >= 12 + MFA beats complexity rules alone.

```text
Claim / Security Property          | Technical Mechanism & Why It Holds
-----------------------------------|------------------------------------------
                                   |
                                   |
```
