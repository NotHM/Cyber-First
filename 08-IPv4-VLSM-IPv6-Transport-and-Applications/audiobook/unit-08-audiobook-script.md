# Cyber-First Audio Episode 08: IPv4 CIDR/VLSM Subnetting, IPv6, ICMP, Transport & App Protocols

> Spoken-word narrative episode formatted cleanly for offline TTS synthesis or student read-along (zero code blocks, zero raw syntax dumps).

## Opening Story & Engineering Challenge

Welcome to Cyber-First, Episode Eight, closing out Volume Two! Today we move up to Layer Three and Layer Four: IPv4 CIDR subnetting, Variable Length Subnet Masking, IPv6, and TCP versus UDP transport. Imagine handing four campus departments flat slash-twenty-four subnets when one room only needs two router link addresses and another needs one hundred desks—or worse, guessing masks and creating overlapping IP ranges that blackhole traffic! [PAUSE 2s] The cure is simple and deterministic: sort every subnet requirement from largest host count down to smallest. Round hosts plus two up to the next power of two, align each block cleanly to its size multiple, and carve contiguous zero-overlap subnets every single time. Memorize your special safety addresses too: private RFC nineteen-eighteen blocks stay inside NAT, one-two-seven tests your own machine, and one-sixty-nine-dot-two-fifty-four screams that DHCP failed! At Layer Four, TCP delivers reliable ordered streams via SYN, SYN-ACK, ACK for SSH and HTTPS, while UDP trades guarantees for raw speed on DNS, DHCP, and NTP. Lock down legacy cleartext ports like Telnet and FTP, and get ready for Volume Three: enterprise VLANs, routing, and perimeter defense! [PAUSE 2s]

## Key Concept Audio Flashcards

Next concept: RFC 1918 Private IPv4 Ranges. 10.0.0.0/8, 172.16.0.0/12 (.16–.31), and 192.168.0.0/16 (require NAT to reach public Internet). [PAUSE 2s]

Next concept: APIPA Link-Local Range. 169.254.0.0/16 — self-assigned automatically when a host's DHCP request receives no reply. [PAUSE 2s]

Next concept: Loopback Address IPv4 & IPv6. 127.0.0.1 (127.0.0.0/8) in IPv4; ::1 in IPv6 — tests local TCP/IP stack without hitting wire. [PAUSE 2s]

Next concept: /26 Mask, Block Size & Usable Hosts. Mask 255.255.255.192, block 64, usable 62 (64 - 2). [PAUSE 2s]

Next concept: VLSM Largest-First Rule. Always sort host requirements descending so power-of-2 boundaries align cleanly with zero overlap. [PAUSE 2s]

Next concept: Wildcard Mask Formula. Bitwise inverse of subnet mask (255.255.255.255 - mask, e.g. /24 -> 0.0.0.255). [PAUSE 2s]


## Closing Recall Challenge

Before opening your code editor or notebook, summarize out loud the primary safety boundary, key commands, and verification test you must pass in Unit 08. [PAUSE 4s] You are ready to build and verify!
