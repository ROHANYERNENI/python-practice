"""Rabin-Karp pattern search with a rolling hash.

Slide a window over the text and compare a hash of the window with the
hash of the pattern. The hash can be updated in O(1) when the window
moves by one character, so most positions are rejected without looking
at the characters at all. A hash match is always verified character by
character, because different strings can share a hash.

Two independent mod primes are used, which makes a false hash match
(and the wasted verification it causes) very unlikely.

Time: O(n + m) average. Space: O(1) extra.
"""


def rabin_karp(text, pattern):
    """Return the start indices of every occurrence of pattern in text."""
    n, m = len(text), len(pattern)
    if m == 0 or m > n:
        return []

    base = 257
    mods = (1_000_000_007, 1_000_000_009)

    def hashes(s):
        result = []
        for mod in mods:
            h = 0
            for ch in s:
                h = (h * base + ord(ch) + 1) % mod
            result.append(h)
        return result

    pattern_hash = hashes(pattern)
    window_hash = hashes(text[:m])
    # base ** (m - 1) mod each prime: weight of the outgoing character.
    high = [pow(base, m - 1, mod) for mod in mods]

    matches = []
    for start in range(n - m + 1):
        if window_hash == pattern_hash and text[start:start + m] == pattern:
            matches.append(start)
        if start == n - m:
            break
        out_ch = ord(text[start]) + 1
        in_ch = ord(text[start + m]) + 1
        for i, mod in enumerate(mods):
            window_hash[i] = ((window_hash[i] - out_ch * high[i]) * base
                              + in_ch) % mod
    return matches


if __name__ == "__main__":
    assert rabin_karp("aaaaa", "aaa") == [0, 1, 2]          # overlapping
    assert rabin_karp("ababcabcababc", "abc") == [2, 5, 10]
    assert rabin_karp("hello world", "world") == [6]
    assert rabin_karp("hello", "xyz") == []
    assert rabin_karp("hi", "hello") == []                  # pattern longer
    assert rabin_karp("hello", "") == []
    assert rabin_karp("", "a") == []
    assert rabin_karp("mississippi", "issi") == [1, 4]

    # Cross-check against a naive search on random small strings.
    import random
    rng = random.Random(42)
    for _ in range(300):
        text = "".join(rng.choice("abc") for _ in range(rng.randint(0, 40)))
        pattern = "".join(rng.choice("abc") for _ in range(rng.randint(1, 5)))
        naive = [i for i in range(len(text) - len(pattern) + 1)
                 if text[i:i + len(pattern)] == pattern]
        assert rabin_karp(text, pattern) == naive, (text, pattern)

    print("rabin_karp_rolling_hash: all tests passed")
