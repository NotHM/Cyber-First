# Teacher 50-Minute Lesson Plan — Lesson 1.3: Storage Subsystems, RAID 0/1/5/6/10, File Systems & ESD/OSHA/EPA Safety

> **Standards:** `ITF+ U3 · A+ U5,10,13` · **Unit:** Computing Foundations, Data Representation, Hardware & Safety

## 1. Bell-Ringer Hook (`5 min`)

Frame today's concept around Unit 01's real-world scenario (**The 450-Watt Smoke Test & The Missing Terabyte**) and run `pre-lesson-eval.md` silently before any slide hints.

## 2. Lesson SMART Checkboxes

- [ ] **Student Goal:** Students accurately explain and trace `Storage Subsystems, RAID 0/1/5/6/10, File Systems & ESD/OSHA/EPA Safety` (`ITF+ U3 · A+ U5,10,13`) and execute today's sandbox drill without error.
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

- **Core Focus Check:** `RAID 10 (1+0)` -> `Mirrored pairs striped across pairs (min 4 even drives, 50% capacity); high IOPS + redundancy.`
- **Misconception Check:** `NTFS vs exFAT vs ext4 vs APFS` -> `NTFS (Windows ACLs/journaling), APFS (macOS snapshots), ext4/XFS (Linux), exFAT (cross-platform >4GB).`
- **Applied Exit Verification:** Confirm `python3 code/lesson_demo.py` & `bash code/lesson_demo.sh` run cleanly and link cleanly to unit tests.
