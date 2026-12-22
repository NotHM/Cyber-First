"""Unit 11 Reference Solution — Longest-Prefix Routing, Floating Static & Dijkstra SPF."""

import heapq
import ipaddress


def lookup_longest_prefix(dest_ip: str, routes: list[dict]) -> dict | None:
    ip = ipaddress.IPv4Address(dest_ip.strip())
    matches = []
    for r in routes:
        net = ipaddress.IPv4Network(r["prefix"], strict=False)
        if ip in net:
            matches.append((net.prefixlen, r))
    if not matches:
        return None
    best = min(
        matches,
        key=lambda item: (-item[0], int(item[1].get("ad", 110)), int(item[1].get("metric", 1))),
    )
    return best[1]


def shortest_path_ospf(graph: dict[str, list[tuple[str, int]]], start: str) -> dict[str, int]:
    dist = {start: 0}
    pq: list[tuple[int, str]] = [(0, start)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist.get(u, float("inf")):
            continue
        for v, w in graph.get(u, []):
            nd = d + w
            if nd < dist.get(v, float("inf")):
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    return dist


def check_ospf_adjacency(r1: dict, r2: dict) -> dict[str, object]:
    mismatches = []
    for field in ("area", "hello_sec", "dead_sec", "subnet", "mtu"):
        if r1.get(field) != r2.get(field):
            mismatches.append(field)
    if r1.get("router_id") == r2.get("router_id"):
        mismatches.append("duplicate_router_id")
    return {"full_adjacency": len(mismatches) == 0, "mismatches": mismatches}
