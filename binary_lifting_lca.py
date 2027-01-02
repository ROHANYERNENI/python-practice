"""Lowest common ancestor queries with binary lifting.

Preprocess a rooted tree so each node knows its 1st, 2nd, 4th, 8th, ...
ancestor. To lift a node up by k steps, decompose k in binary and jump
through the precomputed ancestors. For an LCA query, first lift the
deeper node to the same depth, then lift both together from the largest
jump down, stopping just below their meeting point.

Preprocessing: O(n log n). Query: O(log n). Space: O(n log n).
"""

from collections import deque


class BinaryLifting:
    def __init__(self, n, edges, root=0):
        """Build from an undirected tree of n nodes labelled 0..n-1."""
        self.n = n
        self.log = max(1, n.bit_length())
        children = [[] for _ in range(n)]
        for u, v in edges:
            children[u].append(v)
            children[v].append(u)

        self.depth = [-1] * n
        # up[k][v] = the ancestor 2**k steps above v, or -1 if there is none.
        self.up = [[-1] * n for _ in range(self.log)]

        self.depth[root] = 0
        queue = deque([root])
        order = [root]
        while queue:
            node = queue.popleft()
            for nxt in children[node]:
                if self.depth[nxt] == -1:
                    self.depth[nxt] = self.depth[node] + 1
                    self.up[0][nxt] = node
                    queue.append(nxt)
                    order.append(nxt)

        if len(order) != n:
            raise ValueError("edges do not form a single connected tree")

        for k in range(1, self.log):
            for v in range(n):
                mid = self.up[k - 1][v]
                self.up[k][v] = self.up[k - 1][mid] if mid != -1 else -1

    def lift(self, node, steps):
        """Move node up by steps ancestors; -1 if that goes past the root."""
        bit = 0
        while steps and node != -1:
            if steps & 1:
                node = self.up[bit][node]
            steps >>= 1
            bit += 1
        return node

    def lca(self, u, v):
        """Lowest common ancestor of u and v."""
        if self.depth[u] < self.depth[v]:
            u, v = v, u
        u = self.lift(u, self.depth[u] - self.depth[v])
        if u == v:
            return u
        for k in range(self.log - 1, -1, -1):
            if self.up[k][u] != self.up[k][v]:
                u = self.up[k][u]
                v = self.up[k][v]
        return self.up[0][u]

    def distance(self, u, v):
        """Number of edges on the path between u and v."""
        w = self.lca(u, v)
        return self.depth[u] + self.depth[v] - 2 * self.depth[w]


if __name__ == "__main__":
    #        0
    #      /   \
    #     1     2
    #    / \     \
    #   3   4     5
    #  /
    # 6
    tree = BinaryLifting(7, [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (3, 6)])
    assert tree.lca(6, 4) == 1
    assert tree.lca(6, 5) == 0
    assert tree.lca(3, 6) == 3          # ancestor of itself counts
    assert tree.lca(4, 4) == 4
    assert tree.lca(5, 2) == 2
    assert tree.distance(6, 5) == 5
    assert tree.distance(6, 4) == 3
    assert tree.distance(4, 4) == 0
    assert tree.lift(6, 3) == 0
    assert tree.lift(6, 4) == -1        # past the root

    # Cross-check against a naive parent-climbing LCA on random trees.
    import random
    rng = random.Random(7)
    for _ in range(100):
        n = rng.randint(1, 30)
        edges = [(rng.randint(0, i - 1), i) for i in range(1, n)]
        fast = BinaryLifting(n, edges)

        parent = [-1] * n
        for u, v in edges:              # parent of v is u by construction
            parent[v] = u

        def ancestors(x):
            seen = set()
            while x != -1:
                seen.add(x)
                x = parent[x]
            return seen

        for _ in range(20):
            u, v = rng.randrange(n), rng.randrange(n)
            common = ancestors(u) & ancestors(v)
            naive = max(common, key=lambda x: fast.depth[x])
            assert fast.lca(u, v) == naive, (n, edges, u, v)

    print("binary_lifting_lca: all tests passed")
