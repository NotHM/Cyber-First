"""Unit 11 Capstone Solution — Multi-Branch OSPF & Floating Static Failover Engine."""

import heapq


def plan_branch_routing(graph: dict[str, list[tuple[str, int]]], source: str, backup_ad: int) -> dict[str, object]:
    dist = {source: 0}
    pq = [(0, source)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist.get(u, float("inf")):
            continue
        for v, w in graph.get(u, []):
            if d + w < dist.get(v, float("inf")):
                dist[v] = d + w
                heapq.heappush(pq, (d + w, v))
    return {"ospf_costs": dist, "floating_static_valid": backup_ad > 110}
