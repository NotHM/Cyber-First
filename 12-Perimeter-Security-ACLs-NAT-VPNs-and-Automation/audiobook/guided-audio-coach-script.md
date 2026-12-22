# Unit 12 Interactive Active-Recall Coach

Prompt 1: Think carefully about ACL Top-Down First-Match & Implicit Deny. Take four seconds to state your answer aloud. [PAUSE 4s] Check: Router evaluates ACL rules strictly line-by-line, stops on first match, and enforces invisible deny ip any any at bottom. [PAUSE 2s]

Prompt 2: Think carefully about Standard vs Extended ACL Numbers & Logic. Take four seconds to state your answer aloud. [PAUSE 4s] Check: Standard (1–99) filters source IP ONLY (place near destination); Extended (100–199) filters src/dst IP, protocol, and L4 ports (place near source). [PAUSE 2s]

Prompt 3: Think carefully about Shadowed ACL Rule Defect. Take four seconds to state your answer aloud. [PAUSE 4s] Check: A specific deny/permit line sitting below an earlier broader ANY or identical match is NEVER reached. [PAUSE 2s]

Prompt 4: Think carefully about Stateful Inspection vs Stateless ACL. Take four seconds to state your answer aloud. [PAUSE 4s] Check: Stateless router ACLs check every packet independently; Stateful firewalls track active TCP/UDP connections and auto-allow return flows. [PAUSE 2s]

Prompt 5: Think carefully about DMZ (Screened Subnet) Purpose. Take four seconds to state your answer aloud. [PAUSE 4s] Check: Isolates public-facing servers (Web/Mail) in a semi-trusted zone between external ISP and internal corporate LAN. [PAUSE 2s]

Prompt 6: Think carefully about Inside Local vs Inside Global NAT Address. Take four seconds to state your answer aloud. [PAUSE 4s] Check: Inside Local = private RFC1918 LAN IP (192.168.1.10); Inside Global = public routable IP representing that host to the internet. [PAUSE 2s]

Prompt 7: Think carefully about PAT (NAT Overload). Take four seconds to state your answer aloud. [PAUSE 4s] Check: Maps thousands of private (IP, source_port) sessions onto ONE public IPv4 address using unique translated TCP/UDP port numbers. [PAUSE 2s]

Prompt 8: Think carefully about Static 1:1 NAT vs Dynamic NAT. Take four seconds to state your answer aloud. [PAUSE 4s] Check: Static fixes permanent public<->private mapping (e.g., DMZ server); Dynamic pulls temporarily from a pool without port multiplexing. [PAUSE 2s]
