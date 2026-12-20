"""Trie (prefix tree) with insert, exact search, and prefix queries.

Each node stores its children and whether a word ends there. Insert and
lookup both cost O(len(word)), independent of how many words are stored,
which makes a trie handy for autocomplete-style prefix checks.
"""


class TrieNode:
    __slots__ = ("children", "is_end")

    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, TrieNode())
        node.is_end = True

    def _walk(self, text):
        """Return the node reached by following `text`, or None."""
        node = self.root
        for ch in text:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node

    def search(self, word):
        node = self._walk(word)
        return node is not None and node.is_end

    def starts_with(self, prefix):
        return self._walk(prefix) is not None

    def words_with_prefix(self, prefix):
        """Return every stored word beginning with `prefix`, sorted."""
        node = self._walk(prefix)
        if node is None:
            return []
        results = []

        def collect(current, built):
            if current.is_end:
                results.append(built)
            for ch in sorted(current.children):
                collect(current.children[ch], built + ch)

        collect(node, prefix)
        return results


if __name__ == "__main__":
    trie = Trie()
    for word in ["apple", "app", "application", "banana", "band"]:
        trie.insert(word)

    assert trie.search("app")
    assert trie.search("apple")
    assert not trie.search("appl")
    assert not trie.search("orange")
    assert trie.starts_with("appl")
    assert not trie.starts_with("berry")
    assert trie.words_with_prefix("app") == ["app", "apple", "application"]
    assert trie.words_with_prefix("ban") == ["banana", "band"]
    assert trie.words_with_prefix("z") == []

    print("words starting with 'app':", trie.words_with_prefix("app"))
    print("all checks passed")
