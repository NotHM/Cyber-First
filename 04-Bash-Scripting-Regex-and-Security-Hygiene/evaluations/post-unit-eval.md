# Unit 04 Post-Unit Summative Evaluation (Zero Spoilers)

> **Purpose:** Measure mastery after completing all 5 lessons, Bash/Python TDD labs, and Demo Day.

**1.** `[L4]` Why is `rm -rf $BUILD_DIR` dangerous without quotes or `${BUILD_DIR:?}`?
- A. Always deletes /etc
- B. Empty or space-containing BUILD_DIR triggers disastrous deletion
- C. rm ignores -rf
- D. Sets SUID bit

**2.** `[L3]` What does `"$@"` preserve that `$*` breaks when passing `"my log.txt" "audit 2.txt"`?
- A. Keeps each filename intact as 2 separate arguments
- B. Combines both into 1 file
- C. Drops spaces
- D. Runs in background

**3.** `[L3]` In `set -euo pipefail`, a script runs `false | true`. What happens?
- A. Continues because true returned 0
- B. Exits non-zero because pipefail captures false's failure
- C. Hangs forever
- D. Deletes pipe

**4.** `[L3]` Which Python regex matches `CVE-2024-3094` while rejecting `CVE-24-9`?
- A. `CVE-\d{4}-\d{4,7}`
- B. `CVE-.*`
- C. `[A-Z]+`
- D. `\d+`

**5.** `[L4]` Which defect(s) appear in `#!/bin/bash\nNOW=`date`\nrm -rf $TMP`?
- A. Missing strict mode, legacy backticks, unquoted rm var, non-env shebang
- B. Valid production script
- C. Missing Python import
- D. Only missing echo

**6.** `[L4]` What happens if you run `VAR=123; echo 'hello' | read VAR; echo $VAR` in Bash?
- A. Prints 123 because pipe right-hand side runs in a subshell
- B. Prints hello
- C. SyntaxError
- D. Exits 2

**7. Transfer Prompt:** Summarize one real failure prevented by your verified Unit Lab test suite.
