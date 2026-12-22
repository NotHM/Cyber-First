# Teacher 50-Minute Lesson Plan — Lesson 6.3: SELinux MAC, `firewalld`, Kickstart Automation & Rootless Containers

> **Standards:** `RHCSA RH134 U6, U11–13` · **Unit:** Linux Automation, Logging, Storage, SELinux, Firewalld & Containers

## 1. Bell-Ringer Hook (`5 min`)

Frame today's concept around Unit 06's real-world scenario (**The Broken Web Root Context & The Vanished Reboot Logs**) and run `pre-lesson-eval.md` silently before any slide hints.

## 2. Lesson SMART Checkboxes

- [ ] **Student Goal:** Students accurately explain and trace `SELinux MAC, `firewalld`, Kickstart Automation & Rootless Containers` (`RHCSA RH134 U6, U11–13`) and execute today's sandbox drill without error.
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

- **Core Focus Check:** ``tar -czf` vs `tar -xzf` vs `tar -tzf`` -> ``-c` create, `-x` extract, `-t` list contents, `-z` gzip (or `-j` bzip2, `-J` xz), `-f` archive filename.`
- **Misconception Check:** ``rsync -avz` Advantage` -> `Transfers only changed delta blocks incrementally over SSH while preserving attributes.`
- **Applied Exit Verification:** Confirm `python3 code/lesson_demo.py` & `bash code/lesson_demo.sh` run cleanly and link cleanly to unit tests.
