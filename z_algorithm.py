"""Z algorithm for linear-time pattern matching.

For a string s, the Z array stores at each position i the length of the
longest substring starting at i that matches a prefix of s. Maintaining the
rightmost interval [l, r) that matches a prefix lets us reuse earlier work,
giving O(n) time overall.

To find a pattern in a text, run the algorithm on pattern + "$" + text
(the separator must not occur in either) and report every position whose
Z value reaches the pattern length.
"""


def z_array(s):
    """Return the Z array of s (z[0] is defined as 0)."""
    n = len(s)
    z = [0] * n
    left = right = 0  # current Z-box is s[left:right]
    for i in range(1, n):
        if i < right:
            z[i] = min(right - i, z[i - left])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1
        if i + z[i] > right:
            left, right = i, i + z[i]
    return z


def find_pattern(text, pattern):
    """Return all start indices where pattern occurs in text, overlaps included."""
    if not pattern or len(pattern) > len(text):
        return []
    combined = pattern + "$" + text
    z = z_array(combined)
    offset = len(pattern) + 1
    return [i - offset for i in range(offset, len(combined))
            if z[i] >= len(pattern)]


if __name__ == "__main__":
    assert z_array("aaaaa") == [0, 4, 3, 2, 1]
    assert z_array("aabcaabxaaaz") == [0, 1, 0, 0, 3, 1, 0, 0, 2, 2, 1, 0]
    assert z_array("") == []
    assert z_array("x") == [0]

    assert find_pattern("aaaaa", "aa") == [0, 1, 2, 3]
    assert find_pattern("the cat sat on the mat", "at") == [5, 9, 20]
    assert find_pattern("hello", "z") == []
    assert find_pattern("hi", "hello") == []
    assert find_pattern("abc", "") == []

    print("z_array('aabcaabxaaaz') =", z_array("aabcaabxaaaz"))
    print("find_pattern('aaaaa', 'aa') =", find_pattern("aaaaa", "aa"))
    print("All tests passed.")
