"""Dijkstra's algorithm: shortest paths in a weighted graph.

Given an adjacency dict {node: [(neighbour, weight), ...]} with
non-negative weights, find the cheapest distance from a start node to
every reachable node. A min-heap always expands the closest unsettled
node next; stale heap entries (superseded by a shorter path) are skipped.
"""

import heapq
import math


def dijkstra(graph, start):
    distances = {node: math.inf for node in graph}
    distances[start] = 0
    heap = [(0, start)]

    while heap:
        dist, node = heapq.heappop(heap)
        if dist > distances[node]:
            continue  # stale entry; a shorter path already settled this node
        for neighbour, weight in graph.get(node, []):
            candidate = dist + weight
            if candidate < distances.get(neighbour, math.inf):
                distances[neighbour] = candidate
                heapq.heappush(heap, (candidate, neighbour))

    return distances


if __name__ == "__main__":
    graph = {
        "A": [("B", 4), ("C", 1)],
        "B": [("D", 1)],
        "C": [("B", 2), ("D", 5)],
        "D": [("E", 3)],
        "E": [],
        "F": [],  # unreachable from A
    }

    result = dijkstra(graph, "A")
    assert result["A"] == 0
    assert result["B"] == 3  # A -> C -> B beats the direct edge of 4
    assert result["C"] == 1
    assert result["D"] == 4  # A -> C -> B -> D
    assert result["E"] == 7
    assert result["F"] == math.inf

    print("shortest distances from A:", result)
    print("all checks passed")
