# Unit 04 Quiz 2 — Scenario Application & Troubleshooting (Bloom's L3–L5)

14 applied triage and lab-verification scenarios covering Bash Scripting, Regular Expressions, Debugging & Security Hygiene.

---

**1.** `[L4 · Shell-Bash]` Why is `rm -rf $BUILD_DIR` dangerous without quotes or `${BUILD_DIR:?}`?

- **A.** rm ignores -rf
- **B.** Sets SUID bit
- **C.** Empty or space-containing BUILD_DIR triggers disastrous deletion
- **D.** Always deletes /etc

**2.** `[L3 · Shell-Bash]` What does `"$@"` preserve that `$*` breaks when passing `"my log.txt" "audit 2.txt"`?

- **A.** Runs in background
- **B.** Drops spaces
- **C.** Keeps each filename intact as 2 separate arguments
- **D.** Combines both into 1 file

**3.** `[L3 · Shell-Bash]` In `set -euo pipefail`, a script runs `false | true`. What happens?

- **A.** Deletes pipe
- **B.** Continues because true returned 0
- **C.** Hangs forever
- **D.** Exits non-zero because pipefail captures false's failure

**4.** `[L3 · Shell-Bash]` Which Python regex matches `CVE-2024-3094` while rejecting `CVE-24-9`?

- **A.** `[A-Z]+`
- **B.** `CVE-.*`
- **C.** `\d+`
- **D.** `CVE-\d{4}-\d{4,7}`

**5.** `[L4 · Shell-Bash]` Which defect(s) appear in `#!/bin/bash\nNOW=`date`\nrm -rf $TMP`?

- **A.** Only missing echo
- **B.** Missing strict mode, legacy backticks, unquoted rm var, non-env shebang
- **C.** Valid production script
- **D.** Missing Python import

**6.** `[L4 · Shell-Bash]` What happens if you run `VAR=123; echo 'hello' | read VAR; echo $VAR` in Bash?

- **A.** Prints hello
- **B.** Prints 123 because pipe right-hand side runs in a subshell
- **C.** SyntaxError
- **D.** Exits 2

**7.** `[L4 · CompTIA-Sec+]` Evaluate `evaluate_password_policy('Password123!')` against modern NIST/Sec+ guidance.

- **A.** Strong because it has upper, lower, digit, symbol
- **B.** Weak: matches predictable dictionary pattern 'password'
- **C.** Invalid length
- **D.** Requires root check

**8.** `[L3 · CompTIA-ITF+]` Classify these three incidents: DB dump leaked, SHA-256 altered, DNS flood.

- **A.** C, I, A
- **B.** I, A, C
- **C.** A, C, I
- **D.** C, A, I

**9.** `[L3 · Shell-Bash]` Which `trap` guarantees temporary folder `"$TMP_DIR"` cleans up even on early error exit?

- **A.** trap EXIT
- **B.** set +e
- **C.** rm "$TMP_DIR" at bottom only
- **D.** trap 'rm -rf "$TMP_DIR"' EXIT

**10.** `[L4 · Shell-Bash]` In Bash, why does `[[ 10 < 2 ]]` return TRUE while `[[ 10 -lt 2 ]]` returns FALSE?

- **A.** `[[` reverses signs
- **B.** 10 is negative
- **C.** Bash math is base-8
- **D.** `<` compares ASCII strings lexicographically; `-lt` compares ints

**11.** `[L4 · Shell-Bash]` Why prefer `source lib.sh` in unit test runners (`test_bash_lab.sh`) over `./lib.sh`?

- **A.** source loads functions directly into the test shell's namespace
- **B.** Required by Python
- **C.** source compiles to C
- **D.** ./lib.sh deletes functions

**12.** `[L5 · Shell-Bash]` Design a strict function header validating two mandatory non-empty path args `$1` and `$2`.

- **A.** echo $*
- **B.** src=$1; dst=$2
- **C.** local src="${1:?missing src}" dst="${2:?missing dst}"
- **D.** exit 0

**13.** `[L5 · Shell-Bash]` Why validate Bash scripts in CI using BOTH `bash -n` and `shellcheck`?

- **A.** `bash -n` verifies syntax; `shellcheck` spots quoting/logic bugs
- **B.** Both do identical checks
- **C.** bash -n executes tests
- **D.** shellcheck compiles binaries

**14.** `[L5 · CompTIA-Sec+]` Critique storing API keys inside hardcoded Bash variables committed to Git.

- **A.** Use backticks
- **B.** Safe with `set -e`
- **C.** Harmless if file is chmod 600
- **D.** Leaks secret in Git history; load tokens from env/secret vault

---

## Teacher Answer Key & Certification Crosswalk

| Q | Answer | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **C** | L4 | `Cert: Shell-Bash` | Safety | Unquoted variables split on whitespace and empty vars collapse arguments. |
| **Q2** | **C** | L3 | `Cert: Shell-Bash` | Arguments | `"$@"` expands to `"$1" "$2"` cleanly. |
| **Q3** | **D** | L3 | `Cert: Shell-Bash` | Error Handling | pipefail surfaces failures from earlier stages in a pipeline. |
| **Q4** | **D** | L3 | `Cert: Shell-Bash` | Regex | Requires 4-digit year and 4-to-7 digit ID. |
| **Q5** | **B** | L4 | `Cert: Shell-Bash` | Static Audit | All four anti-patterns undermine reliability and safety. |
| **Q6** | **B** | L4 | `Cert: Shell-Bash` | Subshells | Each stage of a pipeline spawns a subshell whose variable updates vanish at pipe end. |
| **Q7** | **B** | L4 | `Cert: CompTIA-Sec+` | Password Policy | Common dictionary base words get cracked instantly regardless of trailing `!`. |
| **Q8** | **A** | L3 | `Cert: CompTIA-ITF+` | CIA Triad | Leak=Confidentiality, Alter=Integrity, Flood=Availability. |
| **Q9** | **D** | L3 | `Cert: Shell-Bash` | Error Handling | EXIT trap executes regardless of how the script terminates. |
| **Q10** | **D** | L4 | `Cert: Shell-Bash` | Operators | Always use `-eq/-lt/-gt` for integer comparisons. |
| **Q11** | **A** | L4 | `Cert: Shell-Bash` | Execution | Running as a child script prevents caller from invoking defined helper functions. |
| **Q12** | **C** | L5 | `Cert: Shell-Bash` | Defensive Scripting | Parameter expansion `:?` fails cleanly with clear diagnostics. |
| **Q13** | **A** | L5 | `Cert: Shell-Bash` | QA | Combining parser check and static analyzer prevents silent bugs. |
| **Q14** | **D** | L5 | `Cert: CompTIA-Sec+` | Secret Hygiene | Git history retains secrets permanently; inject via env vars or secret managers. |
