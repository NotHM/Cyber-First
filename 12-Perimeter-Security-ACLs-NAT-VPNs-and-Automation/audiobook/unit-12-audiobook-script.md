# Cyber-First Audio Episode 12: Perimeter Security: DMZ, IPv4 ACLs, NAT/PAT, VPN/IPsec, QoS & REST Automation

> Spoken-word narrative episode formatted cleanly for offline TTS synthesis or student read-along (zero code blocks, zero raw syntax dumps).

## Opening Story & Engineering Challenge

Welcome to Cyber-First Volume Three, Episode Twelve—the finale of Enterprise Networking! Today we guard the castle gates and wire telemetry across the enterprise, aligned to Cisco CCNA ENSA. Picture a perimeter audit where an admin adds a new rule to block an attacking IP on port four-forty-three at the bottom of an Access Control List, never realizing Rule Zero already permitted ANY address to the web subnet—so packets match Rule Zero first and walk right past the block! [PAUSE 2s] Never forget: ACLs match top-down, stop on the first hit, and enforce an invisible deny-all at the very bottom. Pair ordered ACLs with DMZ segmentation for public servers and Port Address Translation so private hosts safely share public IPs. Across WAN links, wrap tunnels inside IPsec ESP Tunnel Mode with IKEv2 rather than unencrypted AH. Replace cleartext SNMPv2c community strings with SNMPv3 authPriv, align SIEM clocks with NTP, mark VoIP with QoS DSCP, and automate networks idempotently through REST APIs and automated shadow-rule verification! [PAUSE 2s]

## Key Concept Audio Flashcards

Next concept: ACL Top-Down First-Match & Implicit Deny. Router evaluates ACL rules strictly line-by-line, stops on first match, and enforces invisible deny ip any any at bottom. [PAUSE 2s]

Next concept: Standard vs Extended ACL Numbers & Logic. Standard (1–99) filters source IP ONLY (place near destination); Extended (100–199) filters src/dst IP, protocol, and L4 ports (place near source). [PAUSE 2s]

Next concept: Shadowed ACL Rule Defect. A specific deny/permit line sitting below an earlier broader ANY or identical match is NEVER reached. [PAUSE 2s]

Next concept: Stateful Inspection vs Stateless ACL. Stateless router ACLs check every packet independently; Stateful firewalls track active TCP/UDP connections and auto-allow return flows. [PAUSE 2s]

Next concept: DMZ (Screened Subnet) Purpose. Isolates public-facing servers (Web/Mail) in a semi-trusted zone between external ISP and internal corporate LAN. [PAUSE 2s]

Next concept: Inside Local vs Inside Global NAT Address. Inside Local = private RFC1918 LAN IP (192.168.1.10); Inside Global = public routable IP representing that host to the internet. [PAUSE 2s]


## Closing Recall Challenge

Before opening your code editor or notebook, summarize out loud the primary safety boundary, key commands, and verification test you must pass in Unit 12. [PAUSE 4s] You are ready to build and verify!
