"""Largest rectangle in a histogram.

Given bar heights, find the area of the largest rectangle that fits
inside the histogram. A brute-force check of every pair of bars is
O(n^2); a monotonic increasing stack does it in O(n). The stack keeps
bar indices with increasing heights. When a shorter bar arrives, taller
bars are popped: for a popped bar, the current bar is the first shorter
bar on its right and the new stack top is the first shorter-or-equal
bar on its left, so its widest rectangle is fully determined.
"""


def largest_rectangle_area(heights):
    """Return the area of the largest rectangle in the histogram."""
    stack = []  # indices with increasing heights
    best = 0
    # A sentinel bar of height 0 flushes the stack at the end.
    for i, height in enumerate(heights + [0]):
        while stack and heights[stack[-1]] > height:
            popped = stack.pop()
            left = stack[-1] if stack else -1
            width = i - left - 1
            best = max(best, heights[popped] * width)
        stack.append(i)
    return best


def _brute_force(heights):
    best = 0
    for i in range(len(heights)):
        lowest = heights[i]
        for j in range(i, len(heights)):
            lowest = min(lowest, heights[j])
            best = max(best, lowest * (j - i + 1))
    return best


if __name__ == "__main__":
    import random

    examples = [
        ([2, 1, 5, 6, 2, 3], 10),
        ([2, 4], 4),
        ([], 0),
        ([5], 5),
        ([1, 1, 1, 1], 4),
        ([6, 2, 5, 4, 5, 1, 6], 12),
        ([3, 0, 3], 3),
    ]
    for heights, expected in examples:
        area = largest_rectangle_area(heights)
        print(heights, "->", area)
        assert area == expected, (heights, area, expected)

    # Cross-check against brute force on random histograms.
    rng = random.Random(42)
    for _ in range(300):
        heights = [rng.randint(0, 9) for _ in range(rng.randint(0, 12))]
        assert largest_rectangle_area(heights) == _brute_force(heights), heights

    print("all tests passed")
