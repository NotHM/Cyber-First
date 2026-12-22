# Cyber-First Audio Episode 01: Computing Foundations, Data Representation, Hardware & Safety

> Spoken-word narrative episode formatted cleanly for offline TTS synthesis or student read-along (zero code blocks, zero raw syntax dumps).

## Opening Story & Engineering Challenge

Welcome to Cyber-First Volume One, Episode One. Before we touch a firewall or write a single line of Bash, we start where every real outage or hardware breach begins: inside the machine itself. Imagine powering up your very first forensic workstation. Inside that steel case sit billions of tiny switches flipping strictly between zero and one. Eight of those switches form a byte, and four form a nibble—one clean hexadecimal digit from zero through F. Understanding binary and hex means IP masks and MAC addresses never feel like magic later. Next, look at power and physics. Never size a power supply right at the edge of your parts' wattage—multiply continuous draw by one point two five for twenty-five percent safety headroom. Before touching any circuit board, clip a one-megaohm anti-static strap to bare metal, unplug the wall cord, hold the power button for five seconds to bleed capacitors, and never pry open a sealed power supply unit. [PAUSE 2s] Finally, remember the golden rule of storage arrays: RAID zero stripes data for speed with zero survival margin if a single drive dies, while RAID one mirrors drives, RAID five distributes single-drive parity across three or more disks, and RAID six survives two simultaneous failures. Yet RAID is never a backup—ransomware encrypts a RAID array in seconds, which is why offline backups and safe hardware disposal belong in every engineer's playbook from Day One. [PAUSE 2s]

## Key Concept Audio Flashcards

Next concept: Bit vs Byte vs Nibble. 1 bit = 0 or 1; 1 nibble = 4 bits (1 hex digit); 1 byte = 8 bits (0..255). [PAUSE 2s]

Next concept: Decimal 255 in Binary and Hex. 11111111 base 2 and 0xFF base 16. [PAUSE 2s]

Next concept: KiB vs KB. 1 KiB = 1,024 bytes (2^10); 1 KB = 1,000 bytes (10^3). [PAUSE 2s]

Next concept: Volatile vs Non-Volatile Memory. RAM (DDR4/DDR5) is volatile and clears on power loss; SSD/HDD/NVMe flash is non-volatile. [PAUSE 2s]

Next concept: UEFI Secure Boot Role. Verifies cryptographic signatures on bootloader and OS kernel to block bootkit/evil-maid tampering. [PAUSE 2s]

Next concept: PSU 1.25x Headroom Rule. Multiply continuous component draw by 1.25 so the PSU avoids OCP trips and runs in peak efficiency. [PAUSE 2s]


## Closing Recall Challenge

Before opening your code editor or notebook, summarize out loud the primary safety boundary, key commands, and verification test you must pass in Unit 01. [PAUSE 4s] You are ready to build and verify!
