"""Number of islands in a grid.

A grid contains "1" for land and "0" for water. An island is a group
of land cells connected horizontally or vertically (diagonals do not
count). Count how many islands the grid contains.

Each unvisited land cell starts a flood fill that marks its whole
island as visited, so every cell is processed once: O(rows * cols).
The input grid is left unchanged; visited cells are tracked in a set.
"""


def count_islands(grid):
    """Return the number of islands in a grid of "1"/"0" strings."""
    if not grid or not grid[0]:
        return 0

    rows, cols = len(grid), len(grid[0])
    visited = set()
    islands = 0

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != "1" or (r, c) in visited:
                continue
            islands += 1
            stack = [(r, c)]
            visited.add((r, c))
            while stack:
                x, y = stack.pop()
                for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
                    if (
                        0 <= nx < rows
                        and 0 <= ny < cols
                        and grid[nx][ny] == "1"
                        and (nx, ny) not in visited
                    ):
                        visited.add((nx, ny))
                        stack.append((nx, ny))

    return islands


if __name__ == "__main__":
    grid = [
        "11000",
        "11000",
        "00100",
        "00011",
    ]
    assert count_islands(grid) == 3
    assert count_islands(["111", "010", "111"]) == 1
    assert count_islands(["000", "000"]) == 0
    assert count_islands(["101", "010", "101"]) == 5  # diagonals do not connect
    assert count_islands([]) == 0
    print(count_islands(grid))
