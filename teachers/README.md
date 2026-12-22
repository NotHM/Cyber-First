# Cyber-First — Teacher & Facilitator Portal

Welcome to the **Cyber-First** Faculty Hub. Whether you are a veteran network/security engineer or teaching CTE IT Security / CIS Systems for the first time, every unit equips you with zero-spoiler student labs, Socratic coaching scripts, paper-first worksheets, Kahoot CSVs, 50-question mastery exams, and one-command automated grading.

---

## 1. Quick Navigation Map

| Resource | Path |
|---|---|
| **15-Min Sunday Prep Quickstart** | [`first-year-teacher-quickstart.md`](./first-year-teacher-quickstart.md) |
| **Socratic Coaching & Bug-Hunt Playbook** | [`socratic-and-debugging-playbook.md`](./socratic-and-debugging-playbook.md) |
| **Safe Offline Lab & RoE Facilitation Guide** | [`safe-lab-facilitation.md`](./safe-lab-facilitation.md) |
| **Single-Source Teacher's Editions (`books/`)** | [`books/PUBLISHING.md`](../books/PUBLISHING.md) (`make books-teacher`) |
| **Bloom's L1–L6, 10 Engagement Rules & Hake's $g$** | [`0-documentation/blooms-and-engagement-framework.md`](../0-documentation/blooms-and-engagement-framework.md) |
| **2-Year Scope & Sequence (`ITS/CIS 101–202`)** | [`0-documentation/cte-scope-and-sequence.md`](../0-documentation/cte-scope-and-sequence.md) |
| **3-PDF Objective Coverage Verification** | [`0-documentation/course-verification/README.md`](../0-documentation/course-verification/README.md) |

---

## 2. Essential Teacher CLI Commands (Run from Repository Root)

```bash
# 1. Verify entire repo (Python, Bash -n, Red->Green labs, spoilers, Kahoots, Certs, Links, Books, Audio)
make verify

# 2. Grade a student workspace across all 16 units (1,600 pts)
make grade

# 3. Compile all 4 Teacher's Editions (HTML + EPUB 3.0 with interleaved :::teacher blocks & keys)
make books-teacher

# 4. Compile all 4 zero-spoiler Student Editions + Photocopiable Handwritten Workbooks
make books-student && make workbooks

# 5. Audit 5-pillar course coverage against all 3 source PDFs
make verify-courses
```
