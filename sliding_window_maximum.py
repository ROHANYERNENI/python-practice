"""Sliding window maximum.

Given a list of numbers and a window size k, return the maximum of
every contiguous window of length k, from left to right.

A monotonic decreasing deque stores indices whose values are still
candidates for the maximum. Each index enters and leaves the deque
once, so the total running time is O(n) instead of O(n * k).
"""

from collections import deque


def sliding_window_maximum(nums, k):
    """Return the maximum of each length-k window in nums."""
    if k <= 0:
        raise ValueError("window size must be positive")
    if k > len(nums):
        return []

    window = deque()  # indices, values decreasing from front to back
    result = []

    for i, value in enumerate(nums):
        # Drop indices that have slid out of the window.
        if window and window[0] <= i - k:
            window.popleft()
        # Smaller values behind the new one can never become a maximum.
        while window and nums[window[-1]] <= value:
            window.pop()
        window.append(i)

        if i >= k - 1:
            result.append(nums[window[0]])

    return result


if __name__ == "__main__":
    assert sliding_window_maximum([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]
    assert sliding_window_maximum([9, 8, 7, 6], 2) == [9, 8, 7]
    assert sliding_window_maximum([4, 4, 4], 3) == [4]
    assert sliding_window_maximum([5], 1) == [5]
    assert sliding_window_maximum([1, 2], 5) == []
    print(sliding_window_maximum([1, 3, -1, -3, 5, 3, 6, 7], 3))
