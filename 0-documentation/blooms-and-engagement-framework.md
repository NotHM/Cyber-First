# Bloom's Taxonomy, 10 Engagement Rules, SMART Goals & Evaluation Framework

**Program:** Cyber-First — 2-Year High School CTE IT Security (`11.1999.00`) & Dual-Enrollment (`ITS/CIS 101–202`)  
**Aligned Frameworks:** Revised Bloom's Taxonomy (Anderson & Krathwohl, 2001) · NIST NICE Framework · 2025 CTE Professional Skills (`1.A–9.C`)

---

## 1. Revised Bloom's Taxonomy (`L1` -> `L6`) Across Systems, Networking & Security

| Level | Cognitive Process | Action Verbs | Cyber-First Examples (Bash, Python, Linux, Networking & SecOps) | Primary Assessment Artifacts |
|---|---|---|---|---|
| **L1** | **Remember** | Define, Identify, List, Recall, State | Recall binary/hex weights, OSI 7 layers, IANA ports (`22, 53, 80, 443`), `chmod` octal values (`4/2/1`), CIA triad, STRIDE, `PICERL` phases, or `NIST CSF` functions | Pre-Lesson Bell-Ringers, Flashcards (`96` decks), Kahoot Quiz 1, 50-Q Exam Q1–Q10 |
| **L2** | **Understand** | Classify, Contrast, Describe, Explain, Trace | Explain why `set -euo pipefail` prevents partial failures, contrast Stateless vs. Stateful vs. NGFW firewalls, trace ARP vs. DNS resolution, or explain salted `PBKDF2`/`scrypt` vs. encryption | Slideshow *"Predict Before Running"*, Student Worksheet Part A, Post-Lesson Exit Checks, 50-Q Exam Q11–Q20 |
| **L3** | **Apply** | Compute, Configure, Execute, Implement, Solve | Compute VLSM subnets, write `grep`/`sed`/`awk` log pipelines, configure `chmod` + `setgid` permissions, evaluate ordered ACLs in Python, and compute `SLE`/`ALE` risk | `0-student_files/` Bash & Python TDD Labs (`make grade`), Handwritten Sheets, Quiz 2, 50-Q Exam Q21–Q30 |
| **L4** | **Analyze** | Audit, Correlate, Debug, Diagnose, Inspect | Hunt tiered `:::bug-hunt` traps (shadowed ACLs, unquoted Bash `$var` injection, `0040` POSIX owner-precedence lockouts, SQL string concat, SIEM false positives, MITRE ATT&CK chains) | Worksheet Part C Bug Hunts, Quiz 2, Post-Unit Eval HOTS, 50-Q Exam Q31–Q40 |
| **L5** | **Evaluate** | Critique, Defend, Judge, Prioritize, Validate | Prioritize patches with CVSS + asset criticality, defend Zero Trust `DMZ/VLAN` architectures, select Hot/Warm/Cold DRP tiers from `RPO`/`RTO`, and brief HR/Legal/Execs | Worksheet Part D Critique, Peer Architecture Reviews, 50-Q Exam Q41–Q50 |
| **L6** | **Create** | Architect, Automate, Design, Engineer, Harden | Build end-to-end Bash + Python 3 security auditors, SIEM correlators, VLSM/OSPF/ACL verifiers, and incident runbooks for Demo Day | **Unit Projects (`01–16`)** & **Unit 16 2-Year Capstone** |

---

## 2. Ten Classroom Engagement Rules & Lab Discourse Protocols

1. **Rule 1 — Psychological Safety & Error-as-Telemetry:** Red `unittest` assertions, Bash syntax warnings, and misconfigured lab ACLs are treated as diagnostic telemetry—never embarrassment.
2. **Rule 2 — Mandatory 3–5 Second Wait Time:** Hold 5 seconds of silent think time after every `[L2–L5]` prompt before calling on students so deep systems thinkers process equally with quick responders.
3. **Rule 3 — PRIMM Coding & CLI Cycle (`Predict -> Run -> Investigate -> Modify -> Make`):** Never run shell commands or Python scripts blindly; write down the expected output/exit code *before* pressing Enter.
4. **Rule 4 — Accountable Technical Talk Moves:** Require students to revoice peer reasoning, cite RFCs/standards/layers (*"It fails at OSI Layer 3 because..."*), and provide evidence from logs or packet fields.
5. **Rule 5 — Think-Pair-Share & Equitable Warm Calls:** Pair silent paper/terminal predictions with structured partner debriefs and low-stress warm calls.
6. **Rule 6 — Blue/Purple Driver-Navigator Pair Debugging:** Rotate Driver (keyboard) and Navigator (security policy, edge cases, `man` pages, syntax) every 15 minutes during labs.
7. **Rule 7 — Concrete -> Diagram -> CLI -> Automation (`CRAF`) Progression:** Start with a real outage/breach scenario -> sketch topology/number-line/packet on paper -> run manual Bash commands -> automate & test in Python/Bash TDD.
8. **Rule 8 — Spaced-Retrieval Flashcard Micro-Routines:** Open alternating classes with 3-minute Leitner flashcard retrieval (`python3 tools/flashcard_drill.py --unit XX`).
9. **Rule 9 — Universal Design for Learning (UDL) & Multimodal Access:** Deliver every concept through readable chapters, Reveal.js slides, paper worksheets, spoken-word audio episodes, flashcards, and TDD specs.
10. **Rule 10 — Ethical Rules of Engagement (RoE) & Transparent AI Hygiene:** Never scan or probe unauthorized targets; document every assumption, CVE citation, and AI assistance log honestly.

---

## 3. Trackable SMART Goals & Hake's Normalized Learning Gain ($g$)

Every `unit-guide.md` (`01–16`) contains at least **5 Student** and **5 Teacher** checkboxed (`- [ ]`) SMART goals (**S**pecific, **M**easurable, **A**chievable, **R**elevant, **T**ime-bound), synchronized with per-lesson checkboxes. Both lessons and units measure learning growth via **Hake's Normalized Gain**:

$$g = \frac{\text{Post\%} - \text{Pre\%}}{100 - \text{Pre\%}}$$

- **$g \ge 0.70$:** High Mastery Gain — advance and assign stretch Blue/Red automation tasks.
- **$0.55 \le g < 0.70$:** Target Mastery Gain — benchmark met; reinforce bottom concepts via Leitner Box 1.
- **$g < 0.55$:** Targeted Remediation — run focused `bug-hunt` & paper-first reteach before next unit.
