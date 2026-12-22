# Teacher 50-Minute Lesson Plan — Lesson 2.3: Endpoint Hardening, Licensing, Parameterized SQL & 3-2-1 Backups

> **Standards:** `ITF+ U2, U5 · A+ U8–9, U14` · **Unit:** Operating Systems, Virtualization & Endpoint Hardening

## 1. Bell-Ringer Hook (`5 min`)

Frame today's concept around Unit 02's real-world scenario (**The Overcommitted Hypervisor & The Unpatched Kiosk**) and run `pre-lesson-eval.md` silently before any slide hints.

## 2. Lesson SMART Checkboxes

- [ ] **Student Goal:** Students accurately explain and trace `Endpoint Hardening, Licensing, Parameterized SQL & 3-2-1 Backups` (`ITF+ U2, U5 · A+ U8–9, U14`) and execute today's sandbox drill without error.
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

- **Core Focus Check:** `Least Privilege Standard Account` -> `Daily users run without admin rights, prompting UAC/sudo only for explicit administrative tasks.`
- **Misconception Check:** `Windows Registry vs Linux /etc` -> `Windows stores system/app config in hierarchical Registry hives; Linux uses plain-text files in /etc.`
- **Applied Exit Verification:** Confirm `python3 code/lesson_demo.py` & `bash code/lesson_demo.sh` run cleanly and link cleanly to unit tests.
