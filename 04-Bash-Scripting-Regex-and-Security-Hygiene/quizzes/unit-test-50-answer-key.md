# Unit 04 Summative 50-Question Mastery Exam — Teacher Answer Key

- **Unit:** `04-Bash-Scripting-Regex-and-Security-Hygiene`
- **Certification Alignment:** `50/50` items (`100% >= 75%` required) aligned to `Shell-Bash, CompTIA-ITF+, CompTIA-Sec+`
- **Bloom's Distribution:** L1 Remember (`10`) · L2 Understand (`10`) · L3 Apply (`10`) · L4 Analyze (`10`) · L5 Evaluate/Create (`10`)

| Q | Correct | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **A** | L1 | `Cert: Shell-Bash` | Anatomy | The shebang tells the kernel which interpreter executes the script. |
| **Q2** | **C** | L1 | `Cert: Shell-Bash` | Exit Codes | 0 denotes success across POSIX. |
| **Q3** | **D** | L1 | `Cert: Shell-Bash` | Special Vars | $? captures the previous command's exit status. |
| **Q4** | **A** | L1 | `Cert: Shell-Bash` | Special Vars | $$ returns the shell PID. |
| **Q5** | **A** | L1 | `Cert: Shell-Bash` | Loops | continue skips remaining body statements for the current iteration. |
| **Q6** | **C** | L1 | `Cert: Shell-Bash` | Conditionals | `case ... esac` matches patterns cleanly. |
| **Q7** | **C** | L1 | `Cert: Shell-Bash` | I/O | printf provides deterministic formatted output. |
| **Q8** | **B** | L1 | `Cert: Shell-Bash` | Regex | `^` matches start of line/string. |
| **Q9** | **D** | L1 | `Cert: CompTIA-ITF+` | Security | Core triad of information security. |
| **Q10** | **B** | L1 | `Cert: CompTIA-Sec+` | MFA | Possession factor. |
| **Q11** | **A** | L2 | `Cert: Shell-Bash` | Control Flow | Loop control vs process termination. |
| **Q12** | **D** | L2 | `Cert: Shell-Bash` | Debugging | Reveals exact runtime variable expansions. |
| **Q13** | **A** | L2 | `Cert: Shell-Bash` | Loops | Inverted condition truth sense. |
| **Q14** | **B** | L2 | `Cert: Shell-Bash` | Syntax | Modern POSIX standard. |
| **Q15** | **C** | L2 | `Cert: Shell-Bash` | Safety | Unquoted variables split on IFS whitespace. |
| **Q16** | **A** | L2 | `Cert: Shell-Bash` | Functions | Crucial distinction when sourcing libraries. |
| **Q17** | **C** | L2 | `Cert: CompTIA-Sec+` | Input Validation | Prevents trailing-payload validation bypasses. |
| **Q18** | **C** | L2 | `Cert: CompTIA-Sec+` | Passwords | Screening breached/common words raises cracking cost dramatically. |
| **Q19** | **A** | L2 | `Cert: CompTIA-ITF+` | IAM | Identity verification precedes permission checks. |
| **Q20** | **B** | L2 | `Cert: Shell-Bash` | Error Handling | Fails fast when any pipeline stage breaks. |
| **Q21** | **A** | L3 | `Cert: Shell-Bash` | Regex | Extracts both CVE pattern and IPv4 address. |
| **Q22** | **D** | L3 | `Cert: Shell-Bash` | Strings | `${#var}` returns string character length. |
| **Q23** | **D** | L3 | `Cert: Shell-Bash` | Strings | `^^` converts to uppercase in Bash 4+. |
| **Q24** | **B** | L3 | `Cert: Shell-Bash` | Arrays | Returns number of elements in array. |
| **Q25** | **D** | L3 | `Cert: Shell-Bash` | Operators | `-gt` performs integer comparison. |
| **Q26** | **C** | L3 | `Cert: Shell-Bash` | Linter | Clean script passes every lint rule. |
| **Q27** | **D** | L3 | `Cert: Shell-Bash` | Expansion | `:-` supplies fallback default safely. |
| **Q28** | **C** | L3 | `Cert: Shell-Bash` | Debugging | `-n` parses without executing. |
| **Q29** | **C** | L3 | `Cert: CompTIA-ITF+` | CIA | Locking systems offline disrupts Availability (and exfiltration hits Confidentiality). |
| **Q30** | **B** | L3 | `Cert: Shell-Bash` | File Tests | `-d` tests directory existence. |
| **Q31** | **C** | L4 | `Cert: Shell-Bash` | Safety | WAIT: with `&&`, if `cd` fails it does NOT run `rm`! Wait — without `&&`, i.e., `cd "$TARGET"; rm -rf *`, `cd` failure leaves CWD unchanged and `rm -rf *` wipes CWD! |
| **Q32** | **D** | L4 | `Cert: Shell-Bash` | Safety | Semicolon executes `rm -rf *` regardless of `cd` failure unless `set -e` or `&&` is used. |
| **Q33** | **B** | L4 | `Cert: Shell-Bash` | Loops | Use `while IFS= read -r f; do ... done < files.txt`. |
| **Q34** | **C** | L4 | `Cert: CompTIA-Sec+` | Validation | Regex shape checks alone pass impossible IPv4 octets; parse with `ipaddress`. |
| **Q35** | **C** | L4 | `Cert: Roadmap-Cyber` | Log Triage | Pre-filtering ensures benign logins are excluded from attacker IP counts. |
| **Q36** | **A** | L4 | `Cert: Shell-Bash` | Gotchas | Guard expected zero-match commands with `|| true` or `if grep ...`. |
| **Q37** | **C** | L4 | `Cert: CompTIA-Sec+` | IAM | Predictable transformations defeat naive complexity checks. |
| **Q38** | **D** | L4 | `Cert: Shell-Bash` | Quoting | Quoting protects whitespace; trailing `/.` avoids nesting extra dir layers. |
| **Q39** | **B** | L4 | `Cert: Shell-Bash` | Error Handling | Prevents leaked temp secrets/directories on mid-script failures. |
| **Q40** | **C** | L4 | `Cert: Shell-Bash` | Modern Bash | Clean nesting and readability. |
| **Q41** | **D** | L5 | `Cert: Shell-Bash` | Engineering | Combines strict safety, race-free temp dirs, guaranteed cleanup, and static verification. |
| **Q42** | **C** | L5 | `Cert: Shell-Bash` | Scripting | Prevents accidental glob expansion if log lines contain `*` or spaces. |
| **Q43** | **C** | L5 | `Cert: CompTIA-Sec+` | NIST 800-63B | Aligns with modern NIST 800-63B guidance emphasizing length, breach checks, and phishing-resistant MFA. |
| **Q44** | **A** | L5 | `Cert: CompTIA-Sec+` | AppSec | Never pass untrusted strings to `eval`. |
| **Q45** | **B** | L5 | `Cert: Roadmap-Cyber` | Tool Selection | Right tool for the job balances CLI composability against structured data safety. |
| **Q46** | **B** | L5 | `Cert: CompTIA-ITF+` | Reliability | Prevents corrupted partial writes and orphaned temp artifacts. |
| **Q47** | **A** | L5 | `Cert: Shell-Bash` | Testing | Hermetic sandboxes make automated shell grading safe and deterministic. |
| **Q48** | **C** | L5 | `Cert: Shell-Bash` | CLI Design | Keeps `set -u` active while giving clear operator feedback. |
| **Q49** | **D** | L5 | `Cert: CompTIA-ITF+` | Security Core | CIA spans people, hardware, OS, scripts, networks, and backups. |
| **Q50** | **A** | L5 | `Cert: Shell-Bash` | Engineering Rigor | Layered verification removes human blind spots before deployment. |
