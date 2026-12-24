"""Kth largest element with quickselect.

Find the kth largest value in a list without fully sorting it.
Quickselect partitions around a pivot like quicksort, but only
recurses into the side that contains the answer, giving O(n)
average time. A median-of-three pivot keeps already-sorted inputs
from degenerating to the O(n^2) worst case.

The input list is copied first, so the caller's list is unchanged.
"""


def kth_largest(nums, k):
    """Return the kth largest value in nums (k is 1-based)."""
    if not 1 <= k <= len(nums):
        raise ValueError("k out of range")

    values = list(nums)
    target = len(values) - k  # index the answer would have when sorted

    lo, hi = 0, len(values) - 1
    while lo < hi:
        pivot_index = _partition(values, lo, hi)
        if pivot_index == target:
            break
        if pivot_index < target:
            lo = pivot_index + 1
        else:
            hi = pivot_index - 1

    return values[target]


def _partition(values, lo, hi):
    """Partition values[lo:hi + 1] around a median-of-three pivot."""
    mid = (lo + hi) // 2
    # Order lo, mid, hi so values[mid] is the median of the three.
    if values[mid] < values[lo]:
        values[lo], values[mid] = values[mid], values[lo]
    if values[hi] < values[lo]:
        values[lo], values[hi] = values[hi], values[lo]
    if values[hi] < values[mid]:
        values[mid], values[hi] = values[hi], values[mid]

    values[mid], values[hi] = values[hi], values[mid]
    pivot = values[hi]

    store = lo
    for i in range(lo, hi):
        if values[i] < pivot:
            values[store], values[i] = values[i], values[store]
            store += 1
    values[store], values[hi] = values[hi], values[store]
    return store


if __name__ == "__main__":
    import random

    assert kth_largest([3, 2, 1, 5, 6, 4], 2) == 5
    assert kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4
    assert kth_largest([7], 1) == 7
    assert kth_largest(list(range(1, 101)), 1) == 100
    assert kth_largest(list(range(1, 101)), 100) == 1

    rng = random.Random(42)
    for _ in range(200):
        data = [rng.randint(-50, 50) for _ in range(rng.randint(1, 40))]
        k = rng.randint(1, len(data))
        assert kth_largest(data, k) == sorted(data)[-k]

    print(kth_largest([3, 2, 1, 5, 6, 4], 2))
