"""Kruskal's minimum spanning tree.

Given an undirected weighted graph as a list of (weight, u, v) edges
over nodes 0..n-1, find a minimum spanning tree: the cheapest set of
edges that connects every node without forming a cycle.

Kruskal's algorithm sorts edges by weight and adds each edge unless
its endpoints are already connected (checked with union-find).
Runs in O(E log E), dominated by the sort. Returns (total_cost,
chosen_edges), or None when the graph is disconnected.
"""


class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        return True


def kruskal_mst(n, edges):
    uf = UnionFind(n)
    chosen = []
    total = 0
    for weight, u, v in sorted(edges):
        if uf.union(u, v):
            chosen.append((weight, u, v))
            total += weight
            if len(chosen) == n - 1:
                break
    if n > 1 and len(chosen) != n - 1:
        return None
    return total, chosen


if __name__ == "__main__":
    # Square 0-1-2-3 with a cheap diagonal.
    edges = [(1, 0, 1), (2, 1, 2), (1, 2, 3), (2, 3, 0), (1, 0, 2)]
    total, chosen = kruskal_mst(4, edges)
    assert total == 3 and len(chosen) == 3

    assert kruskal_mst(1, []) == (0, [])
    assert kruskal_mst(3, [(5, 0, 1)]) is None  # node 2 isolated

    # Negative weights are fine; the cheapest edges still win.
    total, _ = kruskal_mst(3, [(-2, 0, 1), (3, 1, 2), (4, 0, 2)])
    assert total == 1

    print("kruskal_mst: all checks passed")
