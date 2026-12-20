"""Count connected components with Union-Find (disjoint set union).

Problem: given n nodes labelled 0..n-1 and a list of undirected edges,
return how many connected components the graph has. An isolated node
counts as its own component.

Approach: Union-Find with path compression and union by rank, which makes
each union/find operation almost O(1) amortised. Start with n components
and decrement the count whenever an edge joins two different components.
"""


class UnionFind:
    """Disjoint-set union over the elements 0..n-1."""

    def __init__(self, n: int) -> None:
        self.parent = list(range(n))
        self.rank = [0] * n
        self.components = n

    def find(self, x: int) -> int:
        """Return the representative of x's set, compressing the path."""
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != root:
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a: int, b: int) -> bool:
        """Merge the sets containing a and b. True if they were separate."""
        root_a, root_b = self.find(a), self.find(b)
        if root_a == root_b:
            return False
        if self.rank[root_a] < self.rank[root_b]:
            root_a, root_b = root_b, root_a
        self.parent[root_b] = root_a
        if self.rank[root_a] == self.rank[root_b]:
            self.rank[root_a] += 1
        self.components -= 1
        return True


def count_components(n: int, edges: list[tuple[int, int]]) -> int:
    """Return the number of connected components among n nodes."""
    uf = UnionFind(n)
    for a, b in edges:
        uf.union(a, b)
    return uf.components


if __name__ == "__main__":
    assert count_components(0, []) == 0
    assert count_components(5, []) == 5
    assert count_components(5, [(0, 1), (1, 2), (3, 4)]) == 2
    assert count_components(4, [(0, 1), (2, 3), (1, 2)]) == 1
    # A redundant edge inside one component changes nothing.
    assert count_components(3, [(0, 1), (1, 2), (0, 2)]) == 1

    print("components:", count_components(5, [(0, 1), (1, 2), (3, 4)]))
    print("All tests passed.")
