# Teacher 50-Minute Lesson Plan — Lesson 14.1: Defense in Depth (EDR/WAF/DLP), OWASP Top 10 Defenses & Cloud Security (Shared Resp/S3/IaC)

> **Standards:** `CompTIA Sec+ U5–U7` · **Unit:** Defense in Depth, OWASP, Cloud Security, SIEM/SOAR & Digital Forensics

## 1. Bell-Ringer Hook (`5 min`)

Frame today's concept around Unit 14's real-world scenario (**The 2 A.M. Impossible-Travel SIEM Spike & The Public S3 Path Traversal**) and run `pre-lesson-eval.md` silently before any slide hints.

## 2. Lesson SMART Checkboxes

- [ ] **Student Goal:** Students accurately explain and trace `Defense in Depth (EDR/WAF/DLP), OWASP Top 10 Defenses & Cloud Security (Shared Resp/S3/IaC)` (`CompTIA Sec+ U5–U7`) and execute today's sandbox drill without error.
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

- **Core Focus Check:** `Defense in Depth Layers` -> `Overlapping independent controls (Network -> Host/EDR -> App/WAF -> IAM -> Data Crypto) so one failure never leaks crown jewels.`
- **Misconception Check:** `Antivirus (Signature) vs EDR/XDR (Behavioral)` -> `Legacy AV matches known file hashes; EDR monitors live process trees, memory injection, and script behavior across endpoints.`
- **Applied Exit Verification:** Confirm `python3 code/lesson_demo.py` & `bash code/lesson_demo.sh` run cleanly and link cleanly to unit tests.
