# Lesson 8.2 — IPv6 (`Global`/`Link-Local`/`SLAAC`), Router Init & ICMP (`ping`/`traceroute`)

> **Unit 08:** [IPv4 CIDR/VLSM Subnetting, IPv6, ICMP, Transport & App Protocols](../readme.md) · **Standards:** `CCNA ITN U10, U12–13`

## Learning Focus

Compress/expand 128-bit IPv6 addresses, distinguish `2000::/3` vs `fe80::/10`, configure basic router interfaces, and run `ping`/`traceroute`.

## Key Concepts & Guided Practice

1. Review the core standards anchor: `CCNA ITN U10, U12–13`.
2. Trace the Python and Bash reference snippets line by line below before touching lab tests.
3. Reinforce terminology using [Lesson Flashcards](./flashcards.md) and [Slides](./slides/slides.md).

## Worked Python Preview (`code/lesson_demo.py`)

```python
import ipaddress
print("[Unit 08 Worked Demo] CIDR & VLSM Prefix Partition")
net = ipaddress.IPv4Network("10.99.0.0/24")
subs = list(net.subnets(new_prefix=26))
print("Split /24 into /26s:", [str(s) for s in subs[:2]])
```

## Worked Bash Preview (`code/lesson_demo.sh`)

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 08 Bash Demo] Exposed Port Inventory Filter"
printf "22/tcp SSH\n23/tcp Telnet\n443/tcp HTTPS\n" | grep -E "^(23)/" || true
```

## Lesson Navigation

- [Teacher Lesson Plan](./lesson-plan.md) · [Student Worksheet](./student-lesson.md) · [Pre-Eval](./pre-lesson-eval.md) · [Post-Eval](./post-lesson-eval.md) · [Unit Walkthrough](../../0-student_files/unit-08/STUDENT_WALKTHROUGH.md)
