# Cyber-First Audio Episode 07: Network Models, Physical Media, Ethernet Switching & ARP/ND

> Spoken-word narrative episode formatted cleanly for offline TTS synthesis or student read-along (zero code blocks, zero raw syntax dumps).

## Opening Story & Engineering Challenge

Welcome to Cyber-First, Episode Seven! We now cross the bridge from a single Linux server into the networks connecting thousands of machines. Think of the seven-layer OSI model like shipping a sealed letter: Application creates your message, Transport slices it into segments stamped with ports, Network adds logical IP addresses onto packets, Data Link wraps frames with hardware MAC addresses, and Physical blasts raw zeros and ones across copper or light pulses through fiber! [PAUSE 2s] Every medium obeys strict physics: unshielded twisted-pair copper tops out at one hundred meters, Multi-Mode Fiber stretches across campus buildings up to five hundred fifty meters, and laser Single-Mode Fiber crosses kilometers immune to electrical interference. Inside your wiring closet, Layer Two switches don't read IP addresses—they build CAM tables dynamically by watching incoming Source MAC addresses and flooding unknown destinations until each port is learned. Watch out for ARP spoofing: because ARP asks everyone on the LAN 'who owns this IP?' without built-in authentication, an attacker can shout back their own MAC address to intercept traffic—unless defenders monitor duplicate ARP bindings and harden access ports! [PAUSE 2s]

## Key Concept Audio Flashcards

Next concept: OSI 7 Layers (Bottom-Up). 1 Physical (Bits), 2 Data Link (Frame), 3 Network (Packet), 4 Transport (Segment), 5 Session, 6 Presentation, 7 Application. [PAUSE 2s]

Next concept: TCP/IP 4 Layers. Network Access, Internet, Transport, Application. [PAUSE 2s]

Next concept: Encapsulation vs De-encapsulation. Sender wraps lower-layer headers down 7->1; receiver strips headers upward 1->7. [PAUSE 2s]

Next concept: Cat6/Cat6a UTP Max Distance. 100 meters (328 feet) maximum horizontal copper segment; vulnerable to EMI/crosstalk. [PAUSE 2s]

Next concept: Single-Mode (SMF) vs Multi-Mode Fiber (MMF). SMF uses laser (yellow jacket, 10+ km WAN); MMF uses LED/VCSEL (aqua/orange, <= 550 m building/campus). [PAUSE 2s]

Next concept: 48-Bit MAC Address Structure. 6 bytes (12 hex chars): first 24 bits = Vendor OUI; last 24 bits = unique NIC ID. [PAUSE 2s]


## Closing Recall Challenge

Before opening your code editor or notebook, summarize out loud the primary safety boundary, key commands, and verification test you must pass in Unit 07. [PAUSE 4s] You are ready to build and verify!
