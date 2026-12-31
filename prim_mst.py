"""Prim's algorithm for a minimum spanning tree.

Given an undirected weighted graph, grow a tree one vertex at a time:
always add the cheapest edge that connects a vertex already in the tree
to one outside it. A min-heap of candidate edges keeps this at
O(E log V). Returns the tree edges and their total weight, or None
when the graph is disconnected (no spanning tree exists).
"""

import heapq


def prim_mst(num_nodes, edges):
    """edges: list of (u, v, weight), undirected, nodes labelled 0..n-1.

    Returns (total_weight, mst_edges) or None if disconnected.
    """
    if num_nodes <= 0:
        return None
    adjacency = [[] for _ in range(num_nodes)]
    for u, v, w in edges:
        adjacency[u].append((w, v, u))
        adjacency[v].append((w, u, v))

    in_tree = [False] * num_nodes
    in_tree[0] = True
    heap = list(adjacency[0])
    heapq.heapify(heap)

    total = 0
    mst_edges = []
    while heap and len(mst_edges) < num_nodes - 1:
        w, node, parent = heapq.heappop(heap)
        if in_tree[node]:
            continue
        in_tree[node] = True
        total += w
        mst_edges.append((parent, node, w))
        for candidate in adjacency[node]:
            if not in_tree[candidate[1]]:
                heapq.heappush(heap, candidate)

    if len(mst_edges) != num_nodes - 1:
        return None
    return total, mst_edges


if __name__ == "__main__":
    # Square 0-1-2-3 with a cheap diagonal.
    edges = [(0, 1, 1), (1, 2, 2), (2, 3, 1), (3, 0, 4), (0, 2, 3)]
    result = prim_mst(4, edges)
    assert result is not None
    total, mst = result
    assert total == 4, total
    assert len(mst) == 3

    # Single node needs no edges.
    assert prim_mst(1, []) == (0, [])

    # Disconnected graph has no spanning tree.
    assert prim_mst(3, [(0, 1, 5)]) is None

    # A line graph must take every edge.
    total, mst = prim_mst(3, [(0, 1, 7), (1, 2, 8)])
    assert total == 15 and len(mst) == 2

    print("prim_mst: all checks passed")
