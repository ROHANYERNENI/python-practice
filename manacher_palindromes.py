"""Manacher's algorithm: longest palindromic substring in O(n).

Problem: given a string, find its longest palindromic substring.
Expanding around every centre is O(n^2) in the worst case (think of a
string of one repeated character).

Idea: insert a separator between every pair of characters so odd and
even palindromes are handled the same way, then keep track of the
rightmost-reaching palindrome found so far. For a centre inside that
palindrome, its mirror centre gives a free lower bound on the radius,
so each position is only expanded past the current right edge once.
"""


def longest_palindrome(text):
    if not text:
        return ""
    # "abba" -> "^#a#b#b#a#$"; the sentinels stop expansion cleanly.
    padded = "^#" + "#".join(text) + "#$"
    radius = [0] * len(padded)
    centre = 0
    right_edge = 0
    for i in range(1, len(padded) - 1):
        if i < right_edge:
            mirror = 2 * centre - i
            radius[i] = min(right_edge - i, radius[mirror])
        while padded[i + radius[i] + 1] == padded[i - radius[i] - 1]:
            radius[i] += 1
        if i + radius[i] > right_edge:
            centre = i
            right_edge = i + radius[i]

    best = max(range(len(radius)), key=lambda i: radius[i])
    start = (best - radius[best]) // 2
    return text[start:start + radius[best]]


def count_palindromic_substrings(text):
    """Count all palindromic substrings, reusing the same radii."""
    if not text:
        return 0
    padded = "^#" + "#".join(text) + "#$"
    radius = [0] * len(padded)
    centre = 0
    right_edge = 0
    total = 0
    for i in range(1, len(padded) - 1):
        if i < right_edge:
            mirror = 2 * centre - i
            radius[i] = min(right_edge - i, radius[mirror])
        while padded[i + radius[i] + 1] == padded[i - radius[i] - 1]:
            radius[i] += 1
        if i + radius[i] > right_edge:
            centre = i
            right_edge = i + radius[i]
        # radius[i] counts real characters on the longer side, which
        # is exactly the number of palindromes centred at i.
        total += (radius[i] + 1) // 2
    return total


if __name__ == "__main__":
    assert longest_palindrome("babad") in ("bab", "aba")
    assert longest_palindrome("cbbd") == "bb"
    assert longest_palindrome("racecar") == "racecar"
    assert longest_palindrome("a") == "a"
    assert longest_palindrome("") == ""
    assert longest_palindrome("abcdef") in list("abcdef")
    assert longest_palindrome("forgeeksskeegfor") == "geeksskeeg"

    assert count_palindromic_substrings("aaa") == 6
    assert count_palindromic_substrings("abc") == 3
    assert count_palindromic_substrings("abba") == 6
    assert count_palindromic_substrings("") == 0

    # Cross-check the count against brute force on small strings.
    def brute_count(s):
        return sum(
            1
            for a in range(len(s))
            for b in range(a + 1, len(s) + 1)
            if s[a:b] == s[a:b][::-1]
        )

    import itertools

    for length in range(7):
        for chars in itertools.product("ab", repeat=length):
            sample = "".join(chars)
            assert count_palindromic_substrings(sample) == brute_count(sample)
            result = longest_palindrome(sample)
            assert result == result[::-1] and result in sample

    print("longest in 'forgeeksskeegfor':", longest_palindrome("forgeeksskeegfor"))
    print("all tests passed")
