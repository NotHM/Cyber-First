# Unit 10 Paper-First Handwritten Worksheet (Printable — Zero Spoilers)

> **Name:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ · **Date:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_ · **Course:** ITS/CIS 202A · Year 2 Semester 1  
> **Instructions:** Complete all sections in **pencil/pen without calculators or generative tools**, then verify your answers inside [handwritten_check.py](../../0-student_files/unit-10/handwritten_check.py) via `python3 tools/check_handwritten.py --unit 10`.

---

## Part A — Core Recall & Notation (15 Points)

1. List the 4 steps of an IPv4 DHCP lease (`D-O-R-A`): `__________________________________`.  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

2. Which cryptographic key exchange replaces legacy PSK in **WPA3-Personal** to stop offline dictionary attacks? (`___`)  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

3. Which Layer 2 switch defense validates ARP replies against the DHCP Snooping binding database? (`_______________________`)  
   *Work / Scratch Space:*  
   `______________________________________________________________________________`

---

## Part B — Manual Trace / Calculation / Refactoring (25 Points)

4. Given a switch with access ports `Fa0/1–20` and router uplink `Gi0/1`, write which port is `ip dhcp snooping trust` and why `Fa0/1–20` must stay untrusted.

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

5. Explain why combining **Port Security + DHCP Snooping + DAI** eliminates CAM overflow, rogue DHCP gateways, AND ARP cache poisoning together.

```text
Claim / Security Property          | Technical Mechanism & Why It Holds
-----------------------------------|------------------------------------------
                                   |
                                   |
```
