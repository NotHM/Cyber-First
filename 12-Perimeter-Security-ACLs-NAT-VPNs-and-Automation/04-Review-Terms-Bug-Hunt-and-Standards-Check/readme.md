# Lesson 12.4 — Unit 12 Review, Vocabulary Terms, Bug Hunt & CCNA ENSA Check

> **Unit 12:** [Perimeter Security: DMZ, IPv4 ACLs, NAT/PAT, VPN/IPsec, QoS & REST Automation](../readme.md) · **Standards:** `CCNA ENSA Review`

## Learning Focus

Audit shadowed firewall rules, NAT translations, IPsec modes, and SNMPv3 baselines.

## Key Concepts & Guided Practice

1. Review the core standards anchor: `CCNA ENSA Review`.
2. Trace the Python and Bash reference snippets line by line below before touching lab tests.
3. Reinforce terminology using [Lesson Flashcards](./flashcards.md) and [Slides](./slides/slides.md).

## Worked Python Preview (`code/lesson_demo.py`)

```python
print("[Unit 12 Worked Demo] Ordered Top-Down ACL Evaluation")
acl = [("PERMIT", "TCP", 443), ("DENY", "ANY", 443)]
pkt_port = 443
print("Matched first rule:", next(r for r in acl if r[2] == pkt_port))
```

## Worked Bash Preview (`code/lesson_demo.sh`)

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "[Unit 12 Bash Demo] SNMPv3 authPriv Policy Audit"
printf "snmp-server group SEC v3 authPriv\n" | grep -q "authPriv" && echo "SNMPv3 Encrypted Telemetry Active"
```

## Lesson Navigation

- [Teacher Lesson Plan](./lesson-plan.md) · [Student Worksheet](./student-lesson.md) · [Pre-Eval](./pre-lesson-eval.md) · [Post-Eval](./post-lesson-eval.md) · [Unit Walkthrough](../../0-student_files/unit-12/STUDENT_WALKTHROUGH.md)
