# Teacher 50-Minute Lesson Plan — Lesson 13.4: Unit 13 Review, Vocabulary Terms, Bug Hunt & Security+ Ch1–4 Check

> **Standards:** `Security+ Review` · **Unit:** Security Architecture, OSINT, IAM, Zero Trust & Cryptography/PKI

## 1. Bell-Ringer Hook (`5 min`)

Frame today's concept around Unit 13's real-world scenario (**The Unsalted Password Leak & The Implicit-Trust Castle-and-Moat Breach**) and run `pre-lesson-eval.md` silently before any slide hints.

## 2. Lesson SMART Checkboxes

- [ ] **Student Goal:** Students accurately explain and trace `Unit 13 Review, Vocabulary Terms, Bug Hunt & Security+ Ch1–4 Check` (`Security+ Review`) and execute today's sandbox drill without error.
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

- **Core Focus Check:** `Hash vs Encryption` -> `Encryption is two-way reversible with a key; cryptographic hashing (SHA-256) is one-way deterministic integrity fingerprinting.`
- **Misconception Check:** `Why Slow Salted KDFs (`PBKDF2`/`Argon2id`)` -> `Unique random salt blocks precomputed rainbow tables; high iteration/memory work slows GPU password cracking drastically.`
- **Applied Exit Verification:** Confirm `python3 code/lesson_demo.py` & `bash code/lesson_demo.sh` run cleanly and link cleanly to unit tests.
