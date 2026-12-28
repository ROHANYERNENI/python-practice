"""Suffix array construction by prefix doubling.

A suffix array lists the starting indices of a string's suffixes in sorted
order. It is the backbone of fast substring search, longest repeated
substring, and text indexing. Sorting the suffixes directly costs O(n^2 log n)
because comparisons can scan O(n) characters; prefix doubling instead ranks
suffixes by their first 1, 2, 4, ... characters, reusing the previous ranks
so each round is a sort of integer pairs: O(n log^2 n) overall.
"""


def build_suffix_array(text):
    """Return the suffix array of text as a list of starting indices."""
    n = len(text)
    if n == 0:
        return []

    # Initial ranks are just the characters themselves.
    rank = [ord(ch) for ch in text]
    suffixes = list(range(n))
    length = 1
    while True:
        # Sort by (rank of first half, rank of second half); -1 means the
        # second half runs past the end, which sorts before everything.
        suffixes.sort(
            key=lambda i: (rank[i], rank[i + length] if i + length < n else -1)
        )
        new_rank = [0] * n
        for pos in range(1, n):
            prev, cur = suffixes[pos - 1], suffixes[pos]
            prev_key = (rank[prev], rank[prev + length] if prev + length < n else -1)
            cur_key = (rank[cur], rank[cur + length] if cur + length < n else -1)
            new_rank[cur] = new_rank[prev] + (cur_key > prev_key)
        rank = new_rank
        if rank[suffixes[-1]] == n - 1:
            return suffixes  # every suffix has a distinct rank: done
        length *= 2


def count_occurrences(text, pattern, suffix_array=None):
    """Count (possibly overlapping) occurrences of pattern in text.

    Binary-searches the suffix array for the range of suffixes starting with
    pattern, so each query costs O(|pattern| log n) comparisons.
    """
    if not pattern or len(pattern) > len(text):
        return 0
    if suffix_array is None:
        suffix_array = build_suffix_array(text)

    def bound(want_first):
        lo, hi = 0, len(text)
        while lo < hi:
            mid = (lo + hi) // 2
            suffix = text[suffix_array[mid]:suffix_array[mid] + len(pattern)]
            if suffix < pattern or (suffix == pattern and not want_first):
                lo = mid + 1
            else:
                hi = mid
        return lo

    return bound(False) - bound(True)


if __name__ == "__main__":
    assert build_suffix_array("banana") == [5, 3, 1, 0, 4, 2]
    assert build_suffix_array("mississippi") == [10, 7, 4, 1, 0, 9, 8, 6, 3, 5, 2]
    assert build_suffix_array("aaaa") == [3, 2, 1, 0]
    assert build_suffix_array("abc") == [0, 1, 2]
    assert build_suffix_array("") == []

    assert count_occurrences("banana", "ana") == 2
    assert count_occurrences("mississippi", "issi") == 2
    assert count_occurrences("aaaa", "aa") == 3
    assert count_occurrences("banana", "xyz") == 0
    assert count_occurrences("banana", "") == 0

    # Cross-check against the naive definition on random strings.
    import random

    rng = random.Random(42)
    for _ in range(200):
        text = "".join(rng.choice("abc") for _ in range(rng.randint(0, 30)))
        expected = sorted(range(len(text)), key=lambda i: text[i:])
        assert build_suffix_array(text) == expected

    print("suffix_array: all tests passed")
