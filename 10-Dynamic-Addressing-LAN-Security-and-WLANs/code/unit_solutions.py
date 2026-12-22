"""Unit 10 Reference Solution — Port Security, DHCP Snooping, DAI & Wireless WPA3 Audit."""

import ipaddress


def audit_switch_port_hardening(ports: list[dict]) -> dict[str, list[str]]:
    findings = []
    for p in ports:
        if p.get("role") == "access":
            if not p.get("port_security") or not p.get("bpdu_guard") or p.get("dhcp_trusted", False):
                findings.append(p["port"])
    return {"noncompliant_access_ports": sorted(findings)}


def detect_wireless_threats(beacons: list[dict], expected_ssid: str, trusted_bssid_ouis: list[str]) -> list[str]:
    trusted = {o.upper() for o in trusted_bssid_ouis}
    alerts = []
    for b in beacons:
        bssid = b["bssid"].upper()
        oui = ":".join(bssid.split(":")[:3])
        sec = b.get("security", "").upper()
        if b.get("ssid") == expected_ssid:
            if oui not in trusted:
                alerts.append(f"EVIL_TWIN:{bssid}")
            elif sec in ("OPEN", "WEP") or b.get("wps_enabled", False):
                alerts.append(f"WEAK_WLAN_SEC:{bssid}")
    return sorted(alerts)


def select_hsrp_active_router(routers: list[dict]) -> str:
    best = max(routers, key=lambda r: (int(r["priority"]), int(ipaddress.IPv4Address(r["ip"]))))
    return str(best["name"])
