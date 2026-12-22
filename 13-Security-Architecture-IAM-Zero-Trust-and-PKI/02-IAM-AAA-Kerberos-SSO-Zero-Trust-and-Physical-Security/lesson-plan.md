# Teacher 50-Minute Lesson Plan — Lesson 13.2: IAM, AAA (RADIUS/TACACS+/Kerberos), SAML/OIDC, Zero Trust & Physical Controls

> **Standards:** `CompTIA Sec+ U2–U3` · **Unit:** Security Architecture, OSINT, IAM, Zero Trust & Cryptography/PKI

## 1. Bell-Ringer Hook (`5 min`)

Frame today's concept around Unit 13's real-world scenario (**The Unsalted Password Leak & The Implicit-Trust Castle-and-Moat Breach**) and run `pre-lesson-eval.md` silently before any slide hints.

## 2. Lesson SMART Checkboxes

- [ ] **Student Goal:** Students accurately explain and trace `IAM, AAA (RADIUS/TACACS+/Kerberos), SAML/OIDC, Zero Trust & Physical Controls` (`CompTIA Sec+ U2–U3`) and execute today's sandbox drill without error.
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

- **Core Focus Check:** `Kerberos Architecture (KDC, TGT, TGS)` -> `Ticket-based mutual authentication preventing plaintext password hops across Windows AD domains via symmetric session keys.`
- **Misconception Check:** `SAML 2.0 vs OAuth 2.0 vs OIDC` -> `SAML (XML enterprise SSO), OAuth 2.0 (delegated token authorization), OIDC (JSON/JWT identity layer atop OAuth 2.0).`
- **Applied Exit Verification:** Confirm `python3 code/lesson_demo.py` & `bash code/lesson_demo.sh` run cleanly and link cleanly to unit tests.
