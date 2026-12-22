"""Unit 11 Student Lab — Longest-Prefix Routing, Floating Static & Dijkstra SPF."""


def lookup_longest_prefix(dest_ip: str, routes: list[dict]) -> dict | None:
    """Select matching route with highest prefixlen; break ties by lowest administrative distance then metric."""
    raise NotImplementedError("TODO: Implement longest-prefix match router lookup.")


def shortest_path_ospf(graph: dict[str, list[tuple[str, int]]], start: str) -> dict[str, int]:
    """Compute OSPF shortest-cost distances from start node using Dijkstra's algorithm."""
    raise NotImplementedError("TODO: Implement Dijkstra SPF for OSPF cost graph.")


def check_ospf_adjacency(r1: dict, r2: dict) -> dict[str, object]:
    """Verify OSPF neighbor formation: matching area, hello_sec, dead_sec, subnet, and mtu."""
    raise NotImplementedError("TODO: Implement OSPF adjacency mismatch troubleshooter.")
