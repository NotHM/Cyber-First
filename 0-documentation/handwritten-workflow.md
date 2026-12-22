# Paper-First Handwritten Worksheet -> Machine-Verified Code Workflow

Before typing Bash commands or Python code in a crisis—whether an outage bridge call, a Cisco packet trace, or a live incident response—strong engineers sketch the math, bits, routes, and logic **on paper first**.

Every **Cyber-First** unit (`01–16`) includes:
1. **Photocopiable Paper Worksheet (`XX-Unit-Name/handwritten/handwritten-worksheet.md`)** — black-and-white printable sheet with:
   - **Section 1 (Handwritten Applied Calculations):** Binary/hex bit masks, PSU sizing, RAID usable capacity, POSIX `chmod` octal sums, CIDR/VLSM ranges, STP root election, ordered ACL packet traces, PBKDF2/entropy bits, CVSS/ALE risk math.
   - **Section 2 (Formula / Command Refactoring by Hand):** Rearranging network/hardware/risk equations (`C = P * 1.25`, `SLE = AV * EF`, `ALE = SLE * ARO`, `hosts = 2^(32-prefix) - 2`) AND rewriting fragile/buggy one-liners into safe strict Bash forms.
   - **Section 3 (2-Column Security/Logic Proof Outline):** Statement + Justification steps proving *why* an ACL blocks or permits, *why* a `chmod` rule denies access, or *why* a protocol secures CIA properties.
2. **Student Transcription File (`0-student_files/unit-XX/handwritten_check.py`)** — zero-spoiler starter where students transcribe their paper answers and run:
   ```bash
   python3 tools/check_handwritten.py --unit 01
   ```
3. **Instructor Verification Specs (`tools/handwritten_specs/unit_01_spec.py` .. `unit_16_spec.py`)** — deterministic checks validating both the student's final numeric/string answers AND their refactored functions against randomized test inputs!
