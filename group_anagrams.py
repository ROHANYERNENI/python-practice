"""Group anagrams.

Given a list of words, group together the words that are anagrams of each
other (same letters, different order). The key insight is that anagrams
share the same sorted-letter signature, so a dict keyed by that signature
collects each group in one pass. Runs in O(n * k log k) for n words of
length k.
"""

from collections import defaultdict


def group_anagrams(words: list[str]) -> list[list[str]]:
    """Return groups of anagrams, preserving first-seen order of groups."""
    groups: dict[str, list[str]] = defaultdict(list)
    for word in words:
        signature = "".join(sorted(word.lower()))
        groups[signature].append(word)
    return list(groups.values())


if __name__ == "__main__":
    words = ["eat", "tea", "tan", "ate", "nat", "bat"]
    result = group_anagrams(words)
    assert result == [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]
    assert group_anagrams([]) == []
    assert group_anagrams(["listen", "silent", "enlist"]) == [
        ["listen", "silent", "enlist"]
    ]
    assert group_anagrams(["abc", "def"]) == [["abc"], ["def"]]
    print("group_anagrams:", result)
    print("All tests passed.")
