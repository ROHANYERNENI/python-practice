"""Word ladder: shortest chain changing one letter at a time.

Problem: given a start word, a target word, and a dictionary, find the
shortest sequence from start to target where consecutive words differ by
exactly one letter and every intermediate word is in the dictionary.
Return the path itself, or an empty list if no chain exists.

Breadth-first search explores words level by level, so the first time it
reaches the target it has found a shortest chain. Neighbours are found by
trying every letter substitution instead of comparing against the whole
dictionary, which is faster when the dictionary is large.
"""

from collections import deque
from string import ascii_lowercase


def word_ladder(start, target, dictionary):
    words = set(dictionary)
    if target not in words:
        return []
    if start == target:
        return [start]

    queue = deque([start])
    parent = {start: None}
    while queue:
        word = queue.popleft()
        for i in range(len(word)):
            for letter in ascii_lowercase:
                if letter == word[i]:
                    continue
                neighbour = word[:i] + letter + word[i + 1:]
                if neighbour in words and neighbour not in parent:
                    parent[neighbour] = word
                    if neighbour == target:
                        path = [target]
                        while parent[path[-1]] is not None:
                            path.append(parent[path[-1]])
                        return path[::-1]
                    queue.append(neighbour)
    return []


if __name__ == "__main__":
    dictionary = ["hot", "dot", "dog", "lot", "log", "cog"]
    path = word_ladder("hit", "cog", dictionary)
    assert path[0] == "hit" and path[-1] == "cog"
    assert len(path) == 5  # hit -> hot -> dot -> dog -> cog (or via lot/log)
    for a, b in zip(path, path[1:]):
        assert sum(x != y for x, y in zip(a, b)) == 1

    assert word_ladder("hit", "cog", ["hot", "dot"]) == []  # target missing
    assert word_ladder("cat", "dog", ["cot", "cog", "dog"]) == ["cat", "cot", "cog", "dog"]
    assert word_ladder("same", "same", ["same"]) == ["same"]
    assert word_ladder("aaa", "zzz", ["aab", "abb"]) == []  # unreachable

    print("hit -> cog:", " -> ".join(path))
    print("all tests passed")
