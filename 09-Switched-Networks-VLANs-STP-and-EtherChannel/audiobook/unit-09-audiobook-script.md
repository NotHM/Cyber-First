# Cyber-First Audio Episode 09: Switched Networks: 802.1Q VLANs, Inter-VLAN Routing, STP & EtherChannel

> Spoken-word narrative episode formatted cleanly for offline TTS synthesis or student read-along (zero code blocks, zero raw syntax dumps).

## Opening Story & Engineering Challenge

Welcome to Cyber-First Volume Three, Episode Nine! We launch into Year Two enterprise switching, aligned with Cisco CCNA Switching, Routing, and Wireless Essentials. Picture a Monday morning campus outage: two core switches got cabled with redundant trunks, Spanning Tree stayed at default priorities, Native VLAN One sat wide open, and within twelve seconds an Ethernet broadcast storm froze every classroom and cash register. [PAUSE 2s] Why does a Layer Two loop melt hardware faster than a Layer Three loop? Because Ethernet frames carry zero Time-To-Live counter—broadcasts replicate infinitely until interfaces saturate! Spanning Tree solves loops by electing one deterministic Root Bridge using lowest Bridge Priority plus MAC address. Always pin your core switches to priority four-zero-nine-six, flip end-user access ports to PortFast with BPDU Guard, and never allow Native VLAN One on production trunks—pin trunks to a dedicated unused blackhole native VLAN with dynamic trunking disabled to block double-tagging attacks. Finally, bundle redundant trunks using active LACP EtherChannel with identical speed, duplex, and allowed VLAN lists so no bandwidth goes idle! [PAUSE 2s]

## Key Concept Audio Flashcards

Next concept: IEEE 802.1Q Tag Size & Placement. Inserts a 4-byte tag (TPID 0x8100 + 12-bit VID) between Source MAC and Length/Type in Ethernet II frames. [PAUSE 2s]

Next concept: Broadcast Domain vs Collision Domain. A VLAN creates a separate L2 broadcast domain; each switch port is its own collision domain. [PAUSE 2s]

Next concept: Native VLAN Security Best Practice. Never leave traffic on Native VLAN 1; assign trunks to an unused blackhole native VLAN on both ends. [PAUSE 2s]

Next concept: Access Port vs Trunk Port. Access ports belong to a single data VLAN (untagged); trunk ports carry tagged frames for multiple VLANs. [PAUSE 2s]

Next concept: Voice VLAN (mls qos / LLDP-MED). Permits one physical switchport to carry untagged PC data VLAN plus tagged VoIP frames cleanly. [PAUSE 2s]

Next concept: Disable DTP (switchport nonegotiate). Stops attackers from negotiating a rogue trunk via spoofed Dynamic Trunking Protocol frames. [PAUSE 2s]


## Closing Recall Challenge

Before opening your code editor or notebook, summarize out loud the primary safety boundary, key commands, and verification test you must pass in Unit 09. [PAUSE 4s] You are ready to build and verify!
