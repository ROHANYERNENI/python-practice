"""Edit distance (Levenshtein distance) between two strings.

Problem: given two strings, find the minimum number of single-character
insertions, deletions, or substitutions needed to turn one into the other.

Approach: classic dynamic programming. dp[i][j] is the distance between
the first i characters of `a` and the first j characters of `b`. Only the
previous row is needed, so this runs in O(len(a) * len(b)) time and
O(len(b)) space.
"""


def edit_distance(a: str, b: str) -> int:
    """Return the Levenshtein distance between strings a and b."""
    # prev[j] = distance between "" and b[:j] -> j insertions.
    prev = list(range(len(b) + 1))

    for i, char_a in enumerate(a, start=1):
        curr = [i]  # distance between a[:i] and "" -> i deletions.
        for j, char_b in enumerate(b, start=1):
            substitution_cost = 0 if char_a == char_b else 1
            curr.append(
                min(
                    prev[j] + 1,                     # delete char_a
                    curr[j - 1] + 1,                 # insert char_b
                    prev[j - 1] + substitution_cost,  # keep / substitute
                )
            )
        prev = curr

    return prev[len(b)]


if __name__ == "__main__":
    assert edit_distance("", "") == 0
    assert edit_distance("abc", "") == 3
    assert edit_distance("", "abc") == 3
    assert edit_distance("kitten", "sitting") == 3
    assert edit_distance("flaw", "lawn") == 2
    assert edit_distance("python", "python") == 0
    assert edit_distance("intention", "execution") == 5

    print("edit_distance('kitten', 'sitting') =", edit_distance("kitten", "sitting"))
    print("All tests passed.")
