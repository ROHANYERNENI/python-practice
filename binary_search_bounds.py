"""Binary search bounds.

Given a sorted list that may contain duplicates, find the first and last
index at which a target value occurs. Returns (-1, -1) when the target is
absent. Both searches run in O(log n) time by narrowing the window toward
the edge being searched instead of stopping at the first match found.
"""


def first_index(values: list[int], target: int) -> int:
    """Return the leftmost index of target in sorted values, or -1."""
    lo, hi, result = 0, len(values) - 1, -1
    while lo <= hi:
        mid = (lo + hi) // 2
        if values[mid] == target:
            result = mid
            hi = mid - 1  # keep looking left for an earlier match
        elif values[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return result


def last_index(values: list[int], target: int) -> int:
    """Return the rightmost index of target in sorted values, or -1."""
    lo, hi, result = 0, len(values) - 1, -1
    while lo <= hi:
        mid = (lo + hi) // 2
        if values[mid] == target:
            result = mid
            lo = mid + 1  # keep looking right for a later match
        elif values[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return result


def search_range(values: list[int], target: int) -> tuple[int, int]:
    """Return (first, last) index of target, or (-1, -1) if absent."""
    return first_index(values, target), last_index(values, target)


if __name__ == "__main__":
    data = [1, 2, 2, 2, 3, 5, 5, 8]
    assert search_range(data, 2) == (1, 3)
    assert search_range(data, 5) == (5, 6)
    assert search_range(data, 1) == (0, 0)
    assert search_range(data, 4) == (-1, -1)
    assert search_range([], 3) == (-1, -1)
    print("search_range([1, 2, 2, 2, 3, 5, 5, 8], 2) =", search_range(data, 2))
    print("All tests passed.")
