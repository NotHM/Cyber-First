# Teacher 50-Minute Lesson Plan — Lesson 14.3: PICERL Incident Response, Digital Forensics Volatility/Custody & BCP/DRP (`RPO`/`RTO`)

> **Standards:** `CompTIA Sec+ U9–U10` · **Unit:** Defense in Depth, OWASP, Cloud Security, SIEM/SOAR & Digital Forensics

## 1. Bell-Ringer Hook (`5 min`)

Frame today's concept around Unit 14's real-world scenario (**The 2 A.M. Impossible-Travel SIEM Spike & The Public S3 Path Traversal**) and run `pre-lesson-eval.md` silently before any slide hints.

## 2. Lesson SMART Checkboxes

- [ ] **Student Goal:** Students accurately explain and trace `PICERL Incident Response, Digital Forensics Volatility/Custody & BCP/DRP (`RPO`/`RTO`)` (`CompTIA Sec+ U9–U10`) and execute today's sandbox drill without error.
- [ ] **Teacher Goal:** Conduct 2+ Cold-Call / Think-Pair-Share checks verifying conceptual understanding before lab coding.

## 3. Pacing & Bloom's Progression (`50 min`)

| Block | Time | Activity | Bloom's Tier |
|---|---|---|---|
| Entry Check | `0–5 min` | `pre-lesson-eval.md` baseline diagnostic | `L1 Remember` |
| Direct Concept | `5–18 min` | Walkthrough slides (`slides/slides.md`) + `lesson_demo.py`/`.sh` | `L2 Understand` |
| Paper Drill | `18–30 min` | `student-lesson.md` trace & peer pair review | `L3 Apply` |
| Lab / Triage | `30–45 min` | Guided lab implementation or Bug Hunt analysis | `L4 Analyze` |
| Exit Ticket | `45–50 min` | `post-lesson-eval.md` + rapid Key Review | `L5 Evaluate` |

## 4. Check-For-Understanding Keys

- **Core Focus Check:** `S3 Bucket Hardening Baseline` -> `Block Public Access ACLs/policies, enable server-side encryption (KMS), enforce TLS-only transport, and log access.`
- **Misconception Check:** `SIEM vs SOAR` -> `SIEM aggregates and correlates multi-source security logs/alerts; SOAR executes automated response playbooks (block IP, isolate host).`
- **Applied Exit Verification:** Confirm `python3 code/lesson_demo.py` & `bash code/lesson_demo.sh` run cleanly and link cleanly to unit tests.
