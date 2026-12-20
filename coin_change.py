"""Coin change: fewest coins to make an amount.

Given coin denominations and a target amount, return the smallest
number of coins needed to make that amount, or -1 if it is impossible.
Each denomination may be used any number of times.

Idea: dynamic programming. best[a] is the fewest coins for amount a;
it is 1 + min(best[a - coin]) over coins that fit. Building up from 0
to the target gives an O(amount * len(coins)) solution. Greedy fails
here in general (e.g. coins [1, 3, 4], amount 6: greedy gives 4+1+1,
the optimum is 3+3).
"""


def min_coins(coins: list[int], amount: int) -> int:
    """Return the fewest coins needed to make *amount*, or -1."""
    if amount < 0:
        raise ValueError("amount must be non-negative")

    unreachable = amount + 1
    best = [unreachable] * (amount + 1)
    best[0] = 0

    for sub_amount in range(1, amount + 1):
        for coin in coins:
            if coin <= sub_amount:
                best[sub_amount] = min(best[sub_amount], best[sub_amount - coin] + 1)

    return best[amount] if best[amount] != unreachable else -1


if __name__ == "__main__":
    assert min_coins([1, 2, 5], 11) == 3      # 5 + 5 + 1
    assert min_coins([1, 3, 4], 6) == 2       # 3 + 3, greedy would give 3
    assert min_coins([2], 3) == -1
    assert min_coins([1], 0) == 0
    assert min_coins([2, 5, 10], 27) == 4     # 10 + 10 + 5 + 2
    print("coin_change: all tests passed")
