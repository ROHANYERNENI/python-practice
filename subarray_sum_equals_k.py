"""Count subarrays whose sum equals k.

Given a list of integers (which may be negative) and a target k, count
how many contiguous subarrays sum to exactly k.

Idea: prefix sums. If the running sum up to index i is S, then any
earlier prefix sum equal to S - k marks the start of a subarray that
sums to k. Counting how often each prefix sum has occurred gives an
O(n) solution, where brute force would be O(n^2).
"""

from collections import Counter


def count_subarrays(nums: list[int], k: int) -> int:
    """Return the number of contiguous subarrays of *nums* summing to *k*."""
    seen: Counter[int] = Counter({0: 1})  # empty prefix
    running = 0
    total = 0

    for num in nums:
        running += num
        total += seen[running - k]
        seen[running] += 1

    return total


if __name__ == "__main__":
    assert count_subarrays([1, 1, 1], 2) == 2
    assert count_subarrays([1, 2, 3], 3) == 2
    assert count_subarrays([1, -1, 0], 0) == 3
    assert count_subarrays([], 0) == 0
    assert count_subarrays([3], 3) == 1
    assert count_subarrays([-1, -1, 1], 0) == 1
    print("subarray_sum_equals_k: all tests passed")
