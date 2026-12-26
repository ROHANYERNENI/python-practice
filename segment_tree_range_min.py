"""Segment tree for range minimum queries with point updates.

Problem: given a list that changes over time, repeatedly answer
"what is the smallest value between index l and r (inclusive)?"
Scanning the whole range each time is O(n) per query. A segment
tree stores the minimum of each segment in a binary tree laid out
in an array, so both a query and a point update touch O(log n)
nodes.

The tree uses the iterative layout: leaves sit at positions
size .. size + n - 1 where size is the next power of two, and
every internal node holds the minimum of its two children.
"""


class SegmentTree:
    """Range minimum queries with point updates, both O(log n)."""

    def __init__(self, values):
        if not values:
            raise ValueError("values must not be empty")
        self.n = len(values)
        self.size = 1
        while self.size < self.n:
            self.size *= 2
        # Padding leaves past the end stay at infinity so they
        # never win a minimum against a real value.
        self.tree = [float("inf")] * (2 * self.size)
        self.tree[self.size:self.size + self.n] = values
        for i in range(self.size - 1, 0, -1):
            self.tree[i] = min(self.tree[2 * i], self.tree[2 * i + 1])

    def update(self, index, value):
        """Set values[index] = value and refresh the path to the root."""
        if not 0 <= index < self.n:
            raise IndexError("index out of range")
        pos = self.size + index
        self.tree[pos] = value
        pos //= 2
        while pos:
            self.tree[pos] = min(self.tree[2 * pos], self.tree[2 * pos + 1])
            pos //= 2

    def query(self, left, right):
        """Return the minimum on values[left:right + 1] (inclusive)."""
        if not 0 <= left <= right < self.n:
            raise IndexError("range out of bounds")
        left += self.size
        right += self.size
        result = float("inf")
        while left <= right:
            if left % 2 == 1:
                result = min(result, self.tree[left])
                left += 1
            if right % 2 == 0:
                result = min(result, self.tree[right])
                right -= 1
            left //= 2
            right //= 2
        return result


if __name__ == "__main__":
    import random

    data = [5, 2, 8, 1, 9, 3]
    tree = SegmentTree(data)
    assert tree.query(0, 5) == 1
    assert tree.query(0, 2) == 2
    assert tree.query(3, 3) == 1
    assert tree.query(4, 5) == 3

    tree.update(3, 7)
    data[3] = 7
    assert tree.query(0, 5) == 2
    tree.update(0, -4)
    data[0] = -4
    assert tree.query(0, 5) == -4
    assert tree.query(1, 5) == 2

    # Cross-check against brute force on random data and updates.
    rng = random.Random(42)
    for _ in range(200):
        n = rng.randint(1, 40)
        values = [rng.randint(-50, 50) for _ in range(n)]
        seg = SegmentTree(values)
        for _ in range(30):
            if rng.random() < 0.4:
                i = rng.randrange(n)
                values[i] = rng.randint(-50, 50)
                seg.update(i, values[i])
            else:
                a, b = sorted((rng.randrange(n), rng.randrange(n)))
                assert seg.query(a, b) == min(values[a:b + 1])

    print("segment tree ok, min of", data, "is", tree.query(0, len(data) - 1))
