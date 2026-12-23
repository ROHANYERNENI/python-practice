"""Find all occurrences of a pattern in a text using the KMP algorithm.

Knuth-Morris-Pratt precomputes, for each prefix of the pattern, the
length of its longest proper prefix that is also a suffix (the LPS
table). On a mismatch the search falls back using that table instead
of restarting, so the text index never moves backwards and the whole
search runs in O(n + m) time.
"""


def build_lps(pattern):
    """Return the longest-prefix-suffix table for pattern."""
    lps = [0] * len(pattern)
    length = 0  # length of the current longest prefix/suffix match
    i = 1
    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        elif length > 0:
            # Fall back to a shorter prefix and retry this character.
            length = lps[length - 1]
        else:
            lps[i] = 0
            i += 1
    return lps


def find_all(text, pattern):
    """Return the start index of every occurrence of pattern in text.

    Overlapping occurrences are included. An empty pattern matches
    nowhere and returns an empty list.
    """
    if not pattern or len(pattern) > len(text):
        return []
    lps = build_lps(pattern)
    matches = []
    j = 0  # characters of the pattern matched so far
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = lps[j - 1]  # allow overlapping matches
    return matches


if __name__ == "__main__":
    assert build_lps("ababaca") == [0, 0, 1, 2, 3, 0, 1]
    assert build_lps("aaaa") == [0, 1, 2, 3]
    assert build_lps("") == []

    assert find_all("ababcabcabababd", "ababd") == [10]
    assert find_all("aaaaa", "aaa") == [0, 1, 2]  # overlapping
    assert find_all("hello world", "o") == [4, 7]
    assert find_all("abc", "abcd") == []
    assert find_all("abc", "") == []
    assert find_all("", "a") == []

    print(find_all("ababcabcabababd", "ababd"))  # [10]
    print(find_all("aaaaa", "aaa"))  # [0, 1, 2]
    print("All tests passed.")
