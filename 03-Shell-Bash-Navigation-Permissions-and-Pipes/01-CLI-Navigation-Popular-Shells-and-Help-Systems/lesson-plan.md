# Teacher 50-Minute Lesson Plan — Lesson 3.1: Popular Shells, FHS Hierarchy, Navigation, Aliases & Help (`man`/`info`)

> **Standards:** `Shell-Bash · RH124 U1–4` · **Unit:** Shell & Bash Fundamentals: CLI Navigation, Permissions & Pipes

## 1. Bell-Ringer Hook (`5 min`)

Frame today's concept around Unit 03's real-world scenario (**The `0040` Owner Lockout & The 2 AM Auth Log Pipeline**) and run `pre-lesson-eval.md` silently before any slide hints.

## 2. Lesson SMART Checkboxes

- [ ] **Student Goal:** Students accurately explain and trace `Popular Shells, FHS Hierarchy, Navigation, Aliases & Help (`man`/`info`)` (`Shell-Bash · RH124 U1–4`) and execute today's sandbox drill without error.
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

- **Core Focus Check:** `Standard File Descriptors 0, 1, 2` -> `0 = stdin (keyboard/input), 1 = stdout (normal output), 2 = stderr (error messages).`
- **Misconception Check:** `chmod rwx Numeric Values` -> `r (read) = 4, w (write) = 2, x (execute / dir cd) = 1.`
- **Applied Exit Verification:** Confirm `python3 code/lesson_demo.py` & `bash code/lesson_demo.sh` run cleanly and link cleanly to unit tests.
