"""Merge overlapping intervals.

Problem: Given a list of [start, end] intervals, merge all overlapping
intervals and return the merged list sorted by start time.

Approach: sort by start, then walk through keeping a current interval.
If the next interval starts at or before the current end, extend the
current end to max of the two ends. Otherwise, push the current interval
and start a new one.

Time: O(n log n) (the sort). Space: O(n) for the output.
"""


def merge_intervals(intervals):
    if not intervals:
        return []

    ordered = sorted(intervals, key=lambda iv: iv[0])
    merged = [list(ordered[0])]

    for start, end in ordered[1:]:
        last = merged[-1]
        if start <= last[1]:  # overlaps (touching counts as overlap)
            last[1] = max(last[1], end)
        else:
            merged.append([start, end])

    return merged


if __name__ == "__main__":
    assert merge_intervals([]) == []
    assert merge_intervals([[1, 3]]) == [[1, 3]]
    assert merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
    # unsorted input, nested interval, and touching intervals
    assert merge_intervals([[8, 10], [1, 3], [2, 6]]) == [[1, 6], [8, 10]]
    assert merge_intervals([[1, 10], [2, 4], [5, 6]]) == [[1, 10]]
    assert merge_intervals([[1, 4], [4, 5]]) == [[1, 5]]

    demo = [[1, 3], [2, 6], [8, 10], [15, 18]]
    print("input: ", demo)
    print("merged:", merge_intervals(demo))
