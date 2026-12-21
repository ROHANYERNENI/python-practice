"""The 0/1 knapsack problem with dynamic programming.

You have items, each with a weight and a value, and a bag that holds at
most `capacity` weight. Each item can be taken at most once (that is the
"0/1" part). Pick the set of items with the highest total value that
fits, and report both the value and which items were chosen.

dp[w] is the best value achievable with capacity w using the items seen
so far. For each item we scan capacities from high to low, so the item
cannot be counted twice in the same round. A parallel `keep` table
remembers the decisions so the chosen items can be traced back at the
end.
"""


def knapsack(items, capacity):
    # items: list of (name, weight, value)
    dp = [0] * (capacity + 1)
    keep = [[False] * (capacity + 1) for _ in items]

    for i, (name, weight, value) in enumerate(items):
        for w in range(capacity, weight - 1, -1):
            if dp[w - weight] + value > dp[w]:
                dp[w] = dp[w - weight] + value
                keep[i][w] = True

    # Trace back which items were taken, starting from full capacity.
    chosen = []
    w = capacity
    for i in range(len(items) - 1, -1, -1):
        if keep[i][w]:
            name, weight, value = items[i]
            chosen.append(name)
            w -= weight
    return dp[capacity], chosen[::-1]


if __name__ == "__main__":
    gear = [
        ("water bottle", 2, 6),
        ("tent", 5, 14),
        ("stove", 3, 9),
        ("first aid kit", 1, 5),
        ("camera", 4, 11),
    ]
    best_value, chosen = knapsack(gear, capacity=8)
    assert best_value == 25
    chosen_weight = sum(w for name, w, v in gear if name in chosen)
    chosen_value = sum(v for name, w, v in gear if name in chosen)
    assert chosen_weight <= 8
    assert chosen_value == best_value

    assert knapsack([], 10) == (0, [])
    assert knapsack([("heavy", 10, 100)], 5) == (0, [])
    assert knapsack([("a", 1, 3), ("b", 2, 4)], 2) == (4, ["b"])

    print("best value:", best_value, "items:", chosen)
    print("all tests passed")
