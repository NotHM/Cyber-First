# Teacher 50-Minute Lesson Plan — Lesson 4.3: BRE/ERE Regular Expressions, `set -euo pipefail`, `trap`, `set -x` & Security Hygiene

> **Standards:** `Shell-Bash · ITF+ U4–U5` · **Unit:** Bash Scripting, Regular Expressions, Debugging & Security Hygiene

## 1. Bell-Ringer Hook (`5 min`)

Frame today's concept around Unit 04's real-world scenario (**The Unquoted `$TARGET` Wipeout & The Midnight Regex False Positive**) and run `pre-lesson-eval.md` silently before any slide hints.

## 2. Lesson SMART Checkboxes

- [ ] **Student Goal:** Students accurately explain and trace `BRE/ERE Regular Expressions, `set -euo pipefail`, `trap`, `set -x` & Security Hygiene` (`Shell-Bash · ITF+ U4–U5`) and execute today's sandbox drill without error.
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

- **Core Focus Check:** `File Tests `-f`, `-d`, `-e`, `-r`, `-x`` -> ``-f` regular file, `-d` directory, `-e` exists, `-r` readable, `-x` executable.`
- **Misconception Check:** `Numeric vs String Comparison in `[[`` -> ``-eq/-ne/-lt/-gt` compare integers; `==/!=/</>` compare strings lexicographically.`
- **Applied Exit Verification:** Confirm `python3 code/lesson_demo.py` & `bash code/lesson_demo.sh` run cleanly and link cleanly to unit tests.
