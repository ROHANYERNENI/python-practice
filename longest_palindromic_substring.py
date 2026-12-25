"""Longest palindromic substring by expanding around centres.

A palindrome mirrors around its centre, so try every centre (each
character for odd lengths, each gap between characters for even
lengths) and expand outwards while both sides match. Keep the
longest one found. Runs in O(n^2) worst case and O(1) extra space.
"""


def expand(s, left, right):
    while left >= 0 and right < len(s) and s[left] == s[right]:
        left -= 1
        right += 1
    # one step too far on both sides, so slice is (left+1 .. right-1)
    return s[left + 1:right]


def longest_palindrome(s):
    best = ""
    for i in range(len(s)):
        for cand in (expand(s, i, i), expand(s, i, i + 1)):
            if len(cand) > len(best):
                best = cand
    return best


if __name__ == "__main__":
    assert longest_palindrome("babad") in ("bab", "aba")
    assert longest_palindrome("cbbd") == "bb"
    assert longest_palindrome("racecar") == "racecar"
    assert longest_palindrome("forgeeksskeegfor") == "geeksskeeg"
    assert longest_palindrome("") == ""
    assert longest_palindrome("a") == "a"
    assert longest_palindrome("ac") in ("a", "c")
    assert longest_palindrome("aaaa") == "aaaa"

    # cross-check against brute force on small strings
    import itertools

    def brute(s):
        best = ""
        for i in range(len(s)):
            for j in range(i + 1, len(s) + 1):
                sub = s[i:j]
                if sub == sub[::-1] and len(sub) > len(best):
                    best = sub
        return best

    for n in range(7):
        for chars in itertools.product("ab", repeat=n):
            s = "".join(chars)
            assert len(longest_palindrome(s)) == len(brute(s)), s

    print(longest_palindrome("forgeeksskeegfor"))
    print("all tests passed")
