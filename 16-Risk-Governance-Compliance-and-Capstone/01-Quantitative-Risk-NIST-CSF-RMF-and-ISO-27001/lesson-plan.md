# Teacher 50-Minute Lesson Plan — Lesson 16.1: Quantitative/Qualitative Risk (SLE/ALE), Vendor Risk, NIST CSF 2.0, RMF & ISO 27001

> **Standards:** `CompTIA Sec+ U11–U12` · **Unit:** Risk Governance (NIST/ISO), Compliance, Security Automation & Capstone

## 1. Bell-Ringer Hook (`5 min`)

Frame today's concept around Unit 16's real-world scenario (**The \$20,000 Annualized Loss Decision & The Multi-Regulation Audit**) and run `pre-lesson-eval.md` silently before any slide hints.

## 2. Lesson SMART Checkboxes

- [ ] **Student Goal:** Students accurately explain and trace `Quantitative/Qualitative Risk (SLE/ALE), Vendor Risk, NIST CSF 2.0, RMF & ISO 27001` (`CompTIA Sec+ U11–U12`) and execute today's sandbox drill without error.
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

- **Core Focus Check:** `Single Loss Expectancy (`SLE = AV * EF`)` -> `Expected dollar loss from ONE occurrence (`Asset Value x Exposure Factor percentage`).`
- **Misconception Check:** `Annualized Loss Expectancy (`ALE = SLE * ARO`)` -> `Expected yearly dollar loss (`SLE x Annualized Rate of Occurrence`). Buy mitigation if `ALE_saving > control_cost`.`
- **Applied Exit Verification:** Confirm `python3 code/lesson_demo.py` & `bash code/lesson_demo.sh` run cleanly and link cleanly to unit tests.
