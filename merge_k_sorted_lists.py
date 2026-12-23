"""Merge k sorted lists into one sorted list using a min-heap.

Keep the current head of each list in a heap tagged with which list it
came from. Repeatedly pop the smallest head, append it to the result,
and push the next element from that same list. With N elements total
across k lists this runs in O(N log k) time, instead of the O(N log N)
you would get from concatenating everything and sorting.
"""

import heapq


def merge_k_sorted(lists):
    """Return one sorted list merging every sorted list in `lists`."""
    heap = []
    for list_index, lst in enumerate(lists):
        if lst:
            # (value, list_index, element_index); list_index breaks ties
            # so equal values never force a comparison of the lists.
            heapq.heappush(heap, (lst[0], list_index, 0))

    merged = []
    while heap:
        value, list_index, element_index = heapq.heappop(heap)
        merged.append(value)
        next_index = element_index + 1
        if next_index < len(lists[list_index]):
            heapq.heappush(
                heap, (lists[list_index][next_index], list_index, next_index)
            )
    return merged


if __name__ == "__main__":
    assert merge_k_sorted([[1, 4, 5], [1, 3, 4], [2, 6]]) == [1, 1, 2, 3, 4, 4, 5, 6]
    assert merge_k_sorted([]) == []
    assert merge_k_sorted([[], [], []]) == []
    assert merge_k_sorted([[5]]) == [5]
    assert merge_k_sorted([[-3, 0, 9], [-3, 2], []]) == [-3, -3, 0, 2, 9]

    # Cross-check against a plain sort on shuffled inputs.
    import random

    rng = random.Random(42)
    for _ in range(100):
        lists = [
            sorted(rng.randint(-50, 50) for _ in range(rng.randint(0, 12)))
            for _ in range(rng.randint(0, 6))
        ]
        expected = sorted(value for lst in lists for value in lst)
        assert merge_k_sorted(lists) == expected

    print(merge_k_sorted([[1, 4, 5], [1, 3, 4], [2, 6]]))
    print("All tests passed.")
