"""Fenwick tree (binary indexed tree) for prefix sums with point updates.

Problem: given an array that keeps changing, answer "sum of the first k
elements" quickly. Recomputing the sum each time is O(n); a Fenwick tree
does both a point update and a prefix-sum query in O(log n) by storing
partial sums in blocks whose sizes are powers of two.

Indices in the public API are 0-based; internally the tree is 1-based,
where tree[i] holds the sum of the lowbit(i) elements ending at i.
"""


class FenwickTree:
    def __init__(self, values):
        self.n = len(values)
        self.tree = [0] * (self.n + 1)
        for i, value in enumerate(values):
            self.add(i, value)

    def add(self, index, delta):
        """Add delta to the element at index (0-based)."""
        i = index + 1
        while i <= self.n:
            self.tree[i] += delta
            i += i & -i  # move to the next block covering this index

    def prefix_sum(self, index):
        """Sum of elements[0..index] inclusive; index < 0 gives 0."""
        total = 0
        i = index + 1
        while i > 0:
            total += self.tree[i]
            i -= i & -i  # jump to the previous block
        return total

    def range_sum(self, left, right):
        """Sum of elements[left..right] inclusive."""
        return self.prefix_sum(right) - self.prefix_sum(left - 1)


if __name__ == "__main__":
    nums = [3, 1, 4, 1, 5, 9, 2, 6]
    ft = FenwickTree(nums)
    assert ft.prefix_sum(0) == 3
    assert ft.prefix_sum(4) == 14
    assert ft.range_sum(2, 5) == 19
    assert ft.range_sum(0, 7) == sum(nums)

    ft.add(2, 10)  # nums becomes [3, 1, 14, 1, 5, 9, 2, 6]
    assert ft.prefix_sum(2) == 18
    assert ft.range_sum(0, 7) == sum(nums) + 10

    ft.add(0, -3)
    assert ft.range_sum(0, 0) == 0

    empty = FenwickTree([])
    assert empty.prefix_sum(-1) == 0

    print("range_sum(2, 5) after updates:", ft.range_sum(2, 5))
    print("all tests passed")
