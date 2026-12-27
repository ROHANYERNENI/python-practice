"""Longest common subsequence (LCS).

Given two strings, find the longest sequence of characters that
appears in both in the same order (not necessarily consecutively).
For example, the LCS of "abcde" and "ace" is "ace".

Classic dynamic programming: dp[i][j] is the LCS length of the
first i characters of a and the first j of b. Matching characters
extend the diagonal; otherwise we take the better of skipping a
character from either string. We keep the full table so one actual
LCS can be reconstructed by walking back from the corner.
Runs in O(len(a) * len(b)) time and space.
"""


def longest_common_subsequence(a, b):
    n, m = len(a), len(b)
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    # Walk back through the table to rebuild one LCS.
    i, j = n, m
    chars = []
    while i > 0 and j > 0:
        if a[i - 1] == b[j - 1]:
            chars.append(a[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1
    return "".join(reversed(chars))


if __name__ == "__main__":
    assert longest_common_subsequence("abcde", "ace") == "ace"
    assert longest_common_subsequence("", "abc") == ""
    assert longest_common_subsequence("abc", "") == ""
    assert longest_common_subsequence("abc", "def") == ""
    assert longest_common_subsequence("same", "same") == "same"

    result = longest_common_subsequence("AGGTAB", "GXTXAYB")
    assert len(result) == 4  # e.g. "GTAB"

    print("longest_common_subsequence: all checks passed")
