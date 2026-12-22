# Cyber-First Audio Episode 10: Dynamic Addressing (DHCP/SLAAC), FHRP, LAN Security & WLANs

> Spoken-word narrative episode formatted cleanly for offline TTS synthesis or student read-along (zero code blocks, zero raw syntax dumps).

## Opening Story & Engineering Challenge

Welcome to Cyber-First Volume Three, Episode Ten! In this chapter we move to the campus access edge—where users plug laptops into wall jacks and join wireless access points. Imagine arriving ten minutes before a company meeting to discover someone set up a tiny rogue access point broadcasting the official corporate Wi-Fi name with zero encryption, while poisoning local DHCP leases to funnel traffic through their laptop! [PAUSE 2s] Today we eliminate three classic campus attacks in one coordinated stack. First, dynamic addressing: understand the IPv4 Discover, Offer, Request, Acknowledge cycle, use IP helper-address relays cleanly across routed VLANs, and balance IPv6 SLAAC versus Stateful DHCPv6 flags. Second, gateway resilience: configure HSRP with proper priorities and preemption so router failures stay invisible. Third, lock down the switch access edge: cap MAC flooding with Port Security, mark ONLY core server uplinks trusted under DHCP Snooping, and enforce Dynamic ARP Inspection so nobody can impersonate the gateway. Finally, lock wireless networks to WPA3 Simultaneous Authentication of Equals with Protected Management Frames, non-overlapping one-six-eleven channels, WPS turned off permanently, and continuous Evil Twin monitoring! [PAUSE 2s]

## Key Concept Audio Flashcards

Next concept: DHCPv4 DORA Sequence. Discover (bcast 255.255.255.255:67) -> Offer (:68) -> Request -> Acknowledge. [PAUSE 2s]

Next concept: ip helper-address Purpose. Converts client UDP port 67 DHCP broadcasts on a VLAN gateway into unicast relays to a central DHCP server. [PAUSE 2s]

Next concept: SLAAC (Stateless Address Autoconfig). IPv6 host learns /64 prefix from Router Advertisement (A=1, O=0, M=0) and builds its own 64-bit interface ID. [PAUSE 2s]

Next concept: Stateless vs Stateful DHCPv6. Stateless (A=1, O=1, M=0) uses RA for IP + DHCPv6 for DNS only; Stateful (A=0, M=1) assigns IPv6 addresses via DHCPv6. [PAUSE 2s]

Next concept: HSRP Active Election Rule. Highest priority (default 100) becomes Active router holding Virtual IP/MAC; highest IPv4 breaks ties. [PAUSE 2s]

Next concept: HSRP Preemption (standby 1 preempt). Allows a recovered higher-priority router to reclaim the Active gateway role automatically. [PAUSE 2s]


## Closing Recall Challenge

Before opening your code editor or notebook, summarize out loud the primary safety boundary, key commands, and verification test you must pass in Unit 10. [PAUSE 4s] You are ready to build and verify!
