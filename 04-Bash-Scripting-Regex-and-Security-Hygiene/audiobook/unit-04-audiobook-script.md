# Cyber-First Audio Episode 04: Bash Scripting, Regular Expressions, Debugging & Security Hygiene

> Spoken-word narrative episode formatted cleanly for offline TTS synthesis or student read-along (zero code blocks, zero raw syntax dumps).

## Opening Story & Engineering Challenge

Welcome to Cyber-First, Episode Four, wrapping up Volume One! Last episode you ran live Unix pipelines; today you turn those commands into bulletproof, repeatable Bash scripts—and protect yourself from the classic errors that wipe directories in seconds. Picture an unquoted variable inside a cleanup command: if that variable accidentally starts empty, your script tries deleting from root! That is why every Cyber-First script opens with three iron safety rails: stop on errors, stop on unset variables, and stop if any command inside a pipeline fails. Pair that strict mode with an exit trap wrapping a temporary workspace so cleanup runs automatically even when something crashes mid-way. [PAUSE 2s] Next, bring Extended Regular Expressions into your toolkit to hunt IPv4 addresses, failed login usernames, and CVE identifiers inside noisy logs without relying on fragile string splits. Always test scripts dry with syntax check mode and static analysis before running them against real directories. Finally, anchor your automation in core security hygiene: the CIA Triad—Confidentiality, Integrity, and Availability—plus long passphrases backed by multi-factor authentication. Congratulations on finishing Semester One foundations; in Volume Two, we step into enterprise Red Hat Linux administration and Cisco networking! [PAUSE 2s]

## Key Concept Audio Flashcards

Next concept: #!/usr/bin/env bash Advantage. Looks up bash on PATH environment variable portably across Linux (/bin/bash) and macOS/BSD (/usr/local/bin/bash). [PAUSE 2s]

Next concept: set -e (errexit). Aborts script immediately if an unguarded command returns a non-zero exit status. [PAUSE 2s]

Next concept: set -u (nounset). Treats expanding an unset variable as an error instead of silently substituting empty string. [PAUSE 2s]

Next concept: set -o pipefail. Makes a pipeline fail if ANY stage fails, not just the rightmost command. [PAUSE 2s]

Next concept: quoted dollar at vs quoted dollar star. quoted dollar at expands each positional argument separately preserving spaces; quoted dollar star joins into one string. [PAUSE 2s]

Next concept: dollar hash argument count, dollar zero script name, dollar question-mark exit code, double-dollar process ID. dollar hash argument count arg count, dollar zero script name script name, dollar question-mark exit code last exit code, double-dollar process ID current shell PID. [PAUSE 2s]


## Closing Recall Challenge

Before opening your code editor or notebook, summarize out loud the primary safety boundary, key commands, and verification test you must pass in Unit 04. [PAUSE 4s] You are ready to build and verify!
