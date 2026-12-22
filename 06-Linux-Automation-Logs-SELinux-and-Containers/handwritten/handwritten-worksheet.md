# Unit 06 Paper-First Handwritten Worksheet (Printable — Zero Spoilers)

> **Name:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ · **Date:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_ · **Course:** ITS/CIS 102 · Year 1 Semester 2  
> **Instructions:** Complete all sections in **pencil/pen without calculators or generative tools**, then verify your answers inside [handwritten_check.py](../../0-student_files/unit-06/handwritten_check.py) via `python3 tools/check_handwritten.py --unit 06`.

---

## Part A — Core Recall & Notation (15 Points)

1. Write the command that restores default SELinux contexts recursively on `/var/www/html`: `____________________`.  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

2. Which directory must exist (with `Storage=auto`) to make `systemd-journald` logs survive across reboots? (`________________`)  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

3. Write a 5-field `crontab` expression running at `02:15` every Monday through Friday (`______________`).  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

---

## Part B — Manual Trace / Calculation / Refactoring (25 Points)

4. Given `tar -czf backup.tar.gz /etc/ssh`, explain every flag (`-c`, `-z`, `-f`) and write the exact matching extraction + inspection (`-tzf`) commands.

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

5. Write a 2-column explanation proving why SELinux **Mandatory Access Control (MAC)** blocks a compromised Nginx worker from reading `/etc/shadow` even if POSIX permissions were accidentally misconfigured.

```text
Claim / Security Property          | Technical Mechanism & Why It Holds
-----------------------------------|------------------------------------------
                                   |
                                   |
```
