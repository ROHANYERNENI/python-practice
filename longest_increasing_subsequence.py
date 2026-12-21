"""Longest increasing subsequence (LIS) in O(n log n).

Find the length of the longest subsequence (not necessarily contiguous)
whose values are strictly increasing, and also rebuild one such
subsequence.

The classic trick keeps a list `tails`, where tails[i] is the smallest
possible last value of an increasing subsequence of length i + 1 seen so
far. For each new value, binary search finds where it belongs: it either
extends the longest subsequence or improves (lowers) a tail, which can
only help future values extend further. `tails` itself is not always a
real subsequence, so to rebuild one we also remember, for each element,
which previous element it followed.
"""

from bisect import bisect_left


def longest_increasing_subsequence(nums):
    tails = []        # smallest tail value for each length
    tail_index = []   # index in nums of the element providing that tail
    previous = [-1] * len(nums)  # predecessor index in the subsequence

    for i, value in enumerate(nums):
        slot = bisect_left(tails, value)
        if slot == len(tails):
            tails.append(value)
            tail_index.append(i)
        else:
            tails[slot] = value
            tail_index[slot] = i
        if slot > 0:
            previous[i] = tail_index[slot - 1]

    if not tail_index:
        return []

    # Walk the predecessor links back from the end of the longest run.
    result = []
    i = tail_index[-1]
    while i != -1:
        result.append(nums[i])
        i = previous[i]
    return result[::-1]


if __name__ == "__main__":
    assert longest_increasing_subsequence([10, 9, 2, 5, 3, 7, 101, 18]) in (
        [2, 3, 7, 18],
        [2, 5, 7, 101],
        [2, 3, 7, 101],
        [2, 5, 7, 18],
    )
    assert len(longest_increasing_subsequence([0, 1, 0, 3, 2, 3])) == 4
    assert longest_increasing_subsequence([7, 7, 7, 7]) == [7]
    assert longest_increasing_subsequence([]) == []
    assert longest_increasing_subsequence([5, 4, 3, 2, 1]) == [1]

    sample = [3, 10, 2, 1, 20]
    print("LIS of", sample, "is", longest_increasing_subsequence(sample))
    print("all tests passed")
