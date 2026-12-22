# Unit 04 Quiz 1 — Core Concepts & Mental Models (Bloom's L1–L2)

14 certification-aligned conceptual items covering Bash Scripting, Regular Expressions, Debugging & Security Hygiene.

---

**1.** `[L1 · Shell-Bash]` What exit code indicates success in Bash and POSIX conventions?

- **A.** 255
- **B.** 0
- **C.** 1
- **D.** -1

**2.** `[L1 · Shell-Bash]` Which special variable expands to the count of CLI arguments passed to a script?

- **A.** $#
- **B.** $?
- **C.** $0
- **D.** $$

**3.** `[L1 · Shell-Bash]` Which flag enables Extended Regular Expressions in `grep`?

- **A.** -i
- **B.** -E
- **C.** -v
- **D.** -c

**4.** `[L1 · Shell-Bash]` Which strict option treats referencing an undefined variable as a fatal error?

- **A.** set -n
- **B.** set -e
- **C.** set -u
- **D.** set -x

**5.** `[L2 · Shell-Bash]` Why prefer `printf` over `echo` inside portable security scripts?

- **A.** echo ignores variables
- **B.** echo varies across shells on -n/-e flags
- **C.** printf deletes spaces
- **D.** printf encrypts stdout

**6.** `[L2 · Shell-Bash]` What is the difference between `<<EOF` and `<<'EOF'` in heredocs?

- **A.** `<<EOF` deletes comments
- **B.** Both behave identically
- **C.** Single-quoted `'EOF'` disables variable/command expansion inside block
- **D.** Single quotes fail in Bash

**7.** `[L1 · CompTIA-ITF+]` Which CIA pillar is violated when a DDoS flood takes an e-commerce site offline?

- **A.** Confidentiality
- **B.** Availability
- **C.** Integrity
- **D.** Accounting

**8.** `[L1 · CompTIA-ITF+]` Which CIA pillar is violated when an attacker silently modifies grades in a database?

- **A.** Integrity
- **B.** Confidentiality
- **C.** Authentication
- **D.** Availability

**9.** `[L1 · Shell-Bash]` Which command checks Bash script syntax WITHOUT executing any commands?

- **A.** bash -e script.sh
- **B.** source script.sh
- **C.** bash -n script.sh
- **D.** bash -x script.sh

**10.** `[L2 · Shell-Bash]` What does `local count=0` do inside a Bash function?

- **A.** Saves count to /etc
- **B.** Exports to child processes
- **C.** Restricts variable scope strictly to that function
- **D.** Deletes count on line 1

**11.** `[L1 · Shell-Bash]` Which tool provides automated static lint warnings (like SC2086) for Bash scripts?

- **A.** shellcheck
- **B.** gdb
- **C.** tar
- **D.** nmap

**12.** `[L2 · CompTIA-Sec+]` Why pair long passphrases with MFA instead of relying on 8-char symbol passwords alone?

- **A.** MFA defeats stolen/phished credentials
- **B.** 8-char passwords are uncrackable
- **C.** MFA disables encryption
- **D.** Length weakens entropy

**13.** `[L1 · Shell-Bash]` What does `shift` do inside a Bash CLI argument loop?

- **A.** Reverses array order
- **B.** Discards $1 and shifts $2->$1, $3->$2
- **C.** Converts lowercase to uppercase
- **D.** Exits the loop

**14.** `[L1 · Shell-Bash]` Which file test operator checks if `"$path"` is a regular file?

- **A.** -d
- **B.** -f
- **C.** -z
- **D.** -n

---

## Teacher Answer Key & Certification Crosswalk

| Q | Answer | Bloom's | Cert Tag | Standard | Rationale |
|---|---|---|---|---|---|
| **Q1** | **B** | L1 | `Cert: Shell-Bash` | Exit Codes | Exit status 0 means success; 1-255 indicates errors. |
| **Q2** | **A** | L1 | `Cert: Shell-Bash` | Arguments | $# holds the number of positional parameters. |
| **Q3** | **B** | L1 | `Cert: Shell-Bash` | Regex | grep -E interprets ERE syntax (+, ?, |, ()). |
| **Q4** | **C** | L1 | `Cert: Shell-Bash` | Error Handling | -u (nounset) prevents silent empty-string expansion. |
| **Q5** | **B** | L2 | `Cert: Shell-Bash` | I/O | printf behaves identically across Bash/dash/macOS/Linux. |
| **Q6** | **C** | L2 | `Cert: Shell-Bash` | I/O | Quoting the delimiter protects literal configs containing `$`. |
| **Q7** | **B** | L1 | `Cert: CompTIA-ITF+` | ITF+ 6.1 | Availability ensures authorized users can reach systems. |
| **Q8** | **A** | L1 | `Cert: CompTIA-ITF+` | ITF+ 6.1 | Integrity protects data against unauthorized tampering. |
| **Q9** | **C** | L1 | `Cert: Shell-Bash` | Debugging | `-n` (noexec) parses syntax safely. |
| **Q10** | **C** | L2 | `Cert: Shell-Bash` | Functions | Prevents accidental mutation of caller variables. |
| **Q11** | **A** | L1 | `Cert: Shell-Bash` | Debugging | shellcheck catches subtle quoting and subshell bugs. |
| **Q12** | **A** | L2 | `Cert: CompTIA-Sec+` | Authentication | Multi-factor tokens block unauthorized access even if passwords leak. |
| **Q13** | **B** | L1 | `Cert: Shell-Bash` | Arguments | shift advances positional parameters cleanly during flag parsing. |
| **Q14** | **B** | L1 | `Cert: Shell-Bash` | Operators | `-f` checks regular files; `-d` checks directories. |
