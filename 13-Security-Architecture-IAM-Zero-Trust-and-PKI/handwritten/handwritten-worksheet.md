# Unit 13 Paper-First Handwritten Worksheet (Printable — Zero Spoilers)

> **Name:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ · **Date:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_ · **Course:** ITS/CIS 202B · Year 2 Semester 2  
> **Instructions:** Complete all sections in **pencil/pen without calculators or generative tools**, then verify your answers inside [handwritten_check.py](../../0-student_files/unit-13/handwritten_check.py) via `python3 tools/check_handwritten.py --unit 13`.

---

## Part A — Core Recall & Notation (15 Points)

1. List the **CIA Triad** pillars (`______________`, `________`, `____________`) plus **Non-Repudiation**.  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

2. Which Zero Trust motto replaces implicit internal LAN trust? (`_____________ , _____________`)  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

3. Which cryptographic DNS extension prevents forged DNS cache spoofing using digital signatures? (`______`)  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

---

## Part B — Manual Trace / Calculation / Refactoring (25 Points)

4. Contrast `Symmetric (AES-256-GCM)` vs `Asymmetric (RSA/ECC)` vs `KDF (PBKDF2/Argon2)` roles inside one HTTPS/TLS 1.3 handshake.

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

5. Explain why two users with identical passwords MUST produce completely distinct password digests via random per-user salts, AND why slow KDF work factors beat raw SHA-256.

```text
Claim / Security Property          | Technical Mechanism & Why It Holds
-----------------------------------|------------------------------------------
                                   |
                                   |
```
