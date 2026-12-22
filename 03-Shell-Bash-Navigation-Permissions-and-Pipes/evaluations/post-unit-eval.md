# Unit 03 Post-Unit Summative Evaluation (Zero Spoilers)

> **Purpose:** Measure mastery after completing all 5 lessons, Bash/Python TDD labs, and Demo Day.

**1.** `[L3]` Convert `-rwsr-xr-x` to 4-digit octal.
- A. 0755
- B. 2755
- C. 4755
- D. 1755

**2.** `[L3]` Convert `drwxrws---` to 4-digit octal.
- A. 4770
- B. 2770
- C. 1770
- D. 0770

**3.** `[L4]` File `notes.txt` is owned by `alice:devs` with mode `0040`. Can `alice` read it?
- A. Yes via group devs
- B. No: owner bits 000 deny alice immediately
- C. Yes via other
- D. Only on macOS

**4.** `[L3]` Compute default created file permissions when `umask` is `027`.
- A. 750
- B. 640
- C. 664
- D. 600

**5.** `[L3]` Normalize path `/var/log/nginx/../audit/./auth.log`.
- A. /var/log/nginx/audit/auth.log
- B. /var/log/audit/auth.log
- C. /audit/auth.log
- D. /var/audit/auth.log

**6.** `[L4]` Why does `cmd 2>&1 > out.txt` still print errors on the terminal?
- A. stdout is closed
- B. 2>&1 copies original terminal stdout BEFORE stdout points to out.txt
- C. out.txt is read-only
- D. stderr cannot redirect

**7. Transfer Prompt:** Summarize one real failure prevented by your verified Unit Lab test suite.
