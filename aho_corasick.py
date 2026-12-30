"""Aho-Corasick multi-pattern string matching.

Problem: given a text and several patterns, find every occurrence of
every pattern in the text (including overlapping ones) in a single
left-to-right scan.

Idea: build a trie of the patterns, then add "failure links" (like the
fallback links in KMP, generalised to a trie) with a breadth-first
pass. While scanning, each character moves to a child node if possible
or follows failure links until it can. Every node also knows which
patterns end at it or at a node reachable through its output link.

Building the automaton costs O(total pattern length); scanning costs
O(text length + number of matches).
"""

from collections import deque


class AhoCorasick:
    def __init__(self, patterns):
        self.patterns = list(patterns)
        # Each node: children dict, failure link, list of pattern
        # indices ending here (including via failure ancestors).
        self.children = [{}]
        self.fail = [0]
        self.output = [[]]
        for index, pattern in enumerate(self.patterns):
            self._insert(pattern, index)
        self._build_failure_links()

    def _insert(self, pattern, index):
        node = 0
        for char in pattern:
            nxt = self.children[node].get(char)
            if nxt is None:
                nxt = len(self.children)
                self.children[node][char] = nxt
                self.children.append({})
                self.fail.append(0)
                self.output.append([])
            node = nxt
        self.output[node].append(index)

    def _build_failure_links(self):
        queue = deque()
        for child in self.children[0].values():
            self.fail[child] = 0
            queue.append(child)
        while queue:
            node = queue.popleft()
            for char, child in self.children[node].items():
                fallback = self.fail[node]
                while fallback and char not in self.children[fallback]:
                    fallback = self.fail[fallback]
                self.fail[child] = self.children[fallback].get(char, 0)
                # Patterns ending at the failure target also end here,
                # since that target is a suffix of this node's string.
                self.output[child].extend(self.output[self.fail[child]])
                queue.append(child)

    def search(self, text):
        """Return [(start_index, pattern), ...] sorted by end position."""
        matches = []
        node = 0
        for position, char in enumerate(text):
            while node and char not in self.children[node]:
                node = self.fail[node]
            node = self.children[node].get(char, 0)
            for index in self.output[node]:
                pattern = self.patterns[index]
                matches.append((position - len(pattern) + 1, pattern))
        return matches


if __name__ == "__main__":
    automaton = AhoCorasick(["he", "she", "his", "hers"])
    found = automaton.search("ushers")
    assert (1, "she") in found
    assert (2, "he") in found
    assert (2, "hers") in found
    assert len(found) == 3

    # Overlapping occurrences of the same pattern are all reported.
    overlaps = AhoCorasick(["aa"]).search("aaaa")
    assert overlaps == [(0, "aa"), (1, "aa"), (2, "aa")]

    # A pattern that is a suffix of another is still reported.
    nested = AhoCorasick(["abcd", "bcd", "cd", "d"]).search("abcd")
    assert sorted(nested) == [(0, "abcd"), (1, "bcd"), (2, "cd"), (3, "d")]

    assert AhoCorasick(["xyz"]).search("abc") == []
    assert AhoCorasick(["a"]).search("") == []

    print("ushers:", automaton.search("ushers"))
    print("all tests passed")
