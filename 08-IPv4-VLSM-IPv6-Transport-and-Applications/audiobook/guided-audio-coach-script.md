# Unit 08 Interactive Active-Recall Coach

Prompt 1: Think carefully about RFC 1918 Private IPv4 Ranges. Take four seconds to state your answer aloud. [PAUSE 4s] Check: 10.0.0.0/8, 172.16.0.0/12 (.16–.31), and 192.168.0.0/16 (require NAT to reach public Internet). [PAUSE 2s]

Prompt 2: Think carefully about APIPA Link-Local Range. Take four seconds to state your answer aloud. [PAUSE 4s] Check: 169.254.0.0/16 — self-assigned automatically when a host's DHCP request receives no reply. [PAUSE 2s]

Prompt 3: Think carefully about Loopback Address IPv4 & IPv6. Take four seconds to state your answer aloud. [PAUSE 4s] Check: 127.0.0.1 (127.0.0.0/8) in IPv4; ::1 in IPv6 — tests local TCP/IP stack without hitting wire. [PAUSE 2s]

Prompt 4: Think carefully about /26 Mask, Block Size & Usable Hosts. Take four seconds to state your answer aloud. [PAUSE 4s] Check: Mask 255.255.255.192, block 64, usable 62 (64 - 2). [PAUSE 2s]

Prompt 5: Think carefully about VLSM Largest-First Rule. Take four seconds to state your answer aloud. [PAUSE 4s] Check: Always sort host requirements descending so power-of-2 boundaries align cleanly with zero overlap. [PAUSE 2s]

Prompt 6: Think carefully about Wildcard Mask Formula. Take four seconds to state your answer aloud. [PAUSE 4s] Check: Bitwise inverse of subnet mask (255.255.255.255 - mask, e.g. /24 -> 0.0.0.255). [PAUSE 2s]

Prompt 7: Think carefully about RFC 3021 /31 Point-to-Point Links. Take four seconds to state your answer aloud. [PAUSE 4s] Check: Allows 2 usable router-to-router IPs without wasting 2 of 4 addresses as required in /30. [PAUSE 2s]

Prompt 8: Think carefully about IPv6 Link-Local (fe80::/10). Take four seconds to state your answer aloud. [PAUSE 4s] Check: Auto-generated on every IPv6 interface; non-routable off-link and used for neighbor/router discovery & next hops. [PAUSE 2s]
