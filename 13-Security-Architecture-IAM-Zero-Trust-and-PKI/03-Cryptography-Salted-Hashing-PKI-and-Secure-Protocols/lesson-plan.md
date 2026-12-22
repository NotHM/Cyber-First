# Teacher 50-Minute Lesson Plan — Lesson 13.3: Symmetric/Asymmetric Crypto, Salted PBKDF2/HMAC, PKI Chains & TLS/DNSSEC

> **Standards:** `CompTIA Sec+ U4` · **Unit:** Security Architecture, OSINT, IAM, Zero Trust & Cryptography/PKI

## 1. Bell-Ringer Hook (`5 min`)

Frame today's concept around Unit 13's real-world scenario (**The Unsalted Password Leak & The Implicit-Trust Castle-and-Moat Breach**) and run `pre-lesson-eval.md` silently before any slide hints.

## 2. Lesson SMART Checkboxes

- [ ] **Student Goal:** Students accurately explain and trace `Symmetric/Asymmetric Crypto, Salted PBKDF2/HMAC, PKI Chains & TLS/DNSSEC` (`CompTIA Sec+ U4`) and execute today's sandbox drill without error.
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

- **Core Focus Check:** `Least Privilege vs Separation of Duties` -> `Least Privilege grants minimum rights needed; Separation splits critical dual-control tasks so one rogue insider cannot commit fraud.`
- **Misconception Check:** `RBAC vs ABAC vs MAC` -> `RBAC maps permissions to job roles; ABAC evaluates user/device/time attributes dynamically; MAC enforces clearance labels.`
- **Applied Exit Verification:** Confirm `python3 code/lesson_demo.py` & `bash code/lesson_demo.sh` run cleanly and link cleanly to unit tests.
