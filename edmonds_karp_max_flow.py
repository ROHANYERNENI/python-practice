"""Edmonds-Karp maximum flow.

Given a directed graph with capacities, find the maximum flow that can be
sent from a source to a sink. Edmonds-Karp repeatedly finds a shortest
(by number of edges) augmenting path in the residual graph using BFS and
pushes as much flow along it as the bottleneck allows. Using BFS keeps the
number of augmentations polynomial: O(V * E^2) overall.
"""

from collections import deque


def max_flow(num_nodes, edges, source, sink):
    """Return the maximum flow from source to sink.

    edges is a list of (u, v, capacity) triples. Parallel and anti-parallel
    edges are handled by storing residual capacities in a matrix.
    """
    residual = [[0] * num_nodes for _ in range(num_nodes)]
    for u, v, capacity in edges:
        if capacity < 0:
            raise ValueError("capacity must be non-negative")
        residual[u][v] += capacity

    total = 0
    while True:
        # BFS for an augmenting path, remembering each node's parent.
        parent = [-1] * num_nodes
        parent[source] = source
        queue = deque([source])
        while queue and parent[sink] == -1:
            u = queue.popleft()
            for v in range(num_nodes):
                if parent[v] == -1 and residual[u][v] > 0:
                    parent[v] = u
                    queue.append(v)
        if parent[sink] == -1:
            return total  # no augmenting path left

        # Bottleneck capacity along the path found.
        bottleneck = float("inf")
        v = sink
        while v != source:
            bottleneck = min(bottleneck, residual[parent[v]][v])
            v = parent[v]

        # Push the flow: reduce forward residual, add reverse residual so
        # later augmentations can undo flow if that helps.
        v = sink
        while v != source:
            residual[parent[v]][v] -= bottleneck
            residual[v][parent[v]] += bottleneck
            v = parent[v]
        total += bottleneck


if __name__ == "__main__":
    # Classic textbook network; max flow from 0 to 5 is 23.
    edges = [
        (0, 1, 16), (0, 2, 13),
        (1, 2, 10), (2, 1, 4),
        (1, 3, 12), (2, 4, 14),
        (3, 2, 9), (4, 3, 7),
        (3, 5, 20), (4, 5, 4),
    ]
    assert max_flow(6, edges, 0, 5) == 23

    # Simple bottleneck: the middle edge limits everything.
    assert max_flow(3, [(0, 1, 10), (1, 2, 3)], 0, 2) == 3

    # Disconnected sink: no flow at all.
    assert max_flow(3, [(0, 1, 5)], 0, 2) == 0

    # Two disjoint routes add up.
    assert max_flow(4, [(0, 1, 4), (1, 3, 4), (0, 2, 6), (2, 3, 6)], 0, 3) == 10

    # Parallel edges accumulate.
    assert max_flow(2, [(0, 1, 3), (0, 1, 4)], 0, 1) == 7

    print("edmonds_karp_max_flow: all tests passed")
