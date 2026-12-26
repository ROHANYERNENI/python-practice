"""Bellman-Ford shortest paths, including negative edge weights.

Problem: find the cheapest route from a source node to every other
node in a directed graph whose edges can have negative weights.
Dijkstra's algorithm breaks here because a path that looks worse
early can become better after a negative edge. Bellman-Ford instead
relaxes every edge repeatedly: after k rounds, all shortest paths
using at most k edges are correct, and a simple path needs at most
n - 1 edges, so n - 1 rounds are enough. One extra round that
still improves a distance proves a negative cycle is reachable.

Runs in O(n * e) time and O(n) extra space.
"""


def bellman_ford(num_nodes, edges, source):
    """Return (distances, has_negative_cycle).

    edges is a list of (u, v, weight) directed edges. Unreachable
    nodes keep distance float("inf"). If a negative cycle is
    reachable from the source, distances on/after it are meaningless,
    so the flag is reported instead of trusting them.
    """
    dist = [float("inf")] * num_nodes
    dist[source] = 0

    for _ in range(num_nodes - 1):
        changed = False
        for u, v, w in edges:
            if dist[u] != float("inf") and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                changed = True
        if not changed:
            break

    has_negative_cycle = any(
        dist[u] != float("inf") and dist[u] + w < dist[v]
        for u, v, w in edges
    )
    return dist, has_negative_cycle


if __name__ == "__main__":
    # 0 -> 1 (4), 0 -> 2 (5), 1 -> 2 (-3), 2 -> 3 (2), 1 -> 3 (6)
    edges = [(0, 1, 4), (0, 2, 5), (1, 2, -3), (2, 3, 2), (1, 3, 6)]
    dist, cycle = bellman_ford(4, edges, 0)
    assert dist == [0, 4, 1, 3], dist
    assert not cycle

    # Node 4 is unreachable; a negative edge alone is not a cycle.
    dist, cycle = bellman_ford(5, edges, 0)
    assert dist[4] == float("inf")
    assert not cycle

    # 1 -> 2 -> 1 totals -2: reachable negative cycle.
    bad = [(0, 1, 1), (1, 2, -3), (2, 1, 1)]
    _, cycle = bellman_ford(3, bad, 0)
    assert cycle

    # A negative cycle the source cannot reach does not count.
    far = [(0, 1, 2), (2, 3, -3), (3, 2, 1)]
    dist, cycle = bellman_ford(4, far, 0)
    assert dist == [0, 2, float("inf"), float("inf")]
    assert not cycle

    # Single node, no edges.
    assert bellman_ford(1, [], 0) == ([0], False)

    print("bellman-ford ok, distances:", bellman_ford(4, edges, 0)[0])
