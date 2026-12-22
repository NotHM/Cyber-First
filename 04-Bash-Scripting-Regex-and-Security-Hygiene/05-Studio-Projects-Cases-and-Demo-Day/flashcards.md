# Lesson 4.5 Flashcards — Applied Cases (case1–case4) & Bash Linter + Log Triage Demo Day

| Front | Back | Bloom's | Standard | Topic |
|---|---|---|---|---|
| Authentication vs Authorization vs Accounting | AuthN = who you are; AuthZ = what you can access; Accounting = logs of what you did. | L2 Understand | `CompTIA-ITF+` | Access Control |
| Password Length vs Complexity | Long passphrases (>=12-16 chars) resist brute-force better than short symbol substitutions. | L2 Understand | `CompTIA-Sec+` | Passwords |
| MFA Factor Categories | Something you know (PIN), something you have (FIDO2 key), something you are (biometric). | L1 Remember | `CompTIA-Sec+` | Authentication |
| `${VAR:?missing}` Parameter Expansion | Immediately aborts with error message if VAR is unset or empty—prevents dangerous `rm -rf /`. | L3 Apply | `Shell-Bash` | Safety |
| `#!/usr/bin/env bash` Advantage | Looks up `bash` on `$PATH` portably across Linux (`/bin/bash`) and macOS/BSD (`/usr/local/bin/bash`). | L2 Understand | `Shell-Bash` | Anatomy |
| `set -e` (errexit) | Aborts script immediately if an unguarded command returns a non-zero exit status. | L1 Remember | `Shell-Bash` | Error Handling |
| `set -u` (nounset) | Treats expanding an unset variable as an error instead of silently substituting empty string. | L1 Remember | `Shell-Bash` | Error Handling |
| `set -o pipefail` | Makes a pipeline fail if ANY stage fails, not just the rightmost command. | L2 Understand | `Shell-Bash` | Error Handling |
