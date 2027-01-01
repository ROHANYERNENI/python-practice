"""Convex hull via Andrew's monotone chain algorithm.

Given a set of points, the convex hull is the smallest convex polygon that
contains them all. Sorting the points by x (then y) and sweeping left to
right to build the lower hull, then right to left for the upper hull, gives
an O(n log n) algorithm dominated by the sort.

Collinear points on hull edges are excluded, so only the extreme corner
points are returned, in counter-clockwise order starting from the
lexicographically smallest point.
"""


def cross(origin, a, b):
    """Z-component of (a - origin) x (b - origin); > 0 means a left turn."""
    return (a[0] - origin[0]) * (b[1] - origin[1]) - \
           (a[1] - origin[1]) * (b[0] - origin[0])


def convex_hull(points):
    """Return the convex hull of points as a list of (x, y) tuples."""
    pts = sorted(set(points))
    if len(pts) <= 1:
        return pts

    lower = []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)

    upper = []
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)

    # The last point of each half repeats the first point of the other.
    return lower[:-1] + upper[:-1]


def hull_area(hull):
    """Area enclosed by a hull polygon, via the shoelace formula."""
    total = 0
    for (x1, y1), (x2, y2) in zip(hull, hull[1:] + hull[:1]):
        total += x1 * y2 - x2 * y1
    return abs(total) / 2


if __name__ == "__main__":
    square = [(0, 0), (1, 1), (2, 0), (2, 2), (0, 2), (1, 0), (2, 1)]
    hull = convex_hull(square)
    assert hull == [(0, 0), (2, 0), (2, 2), (0, 2)], hull
    assert hull_area(hull) == 4.0

    triangle = [(0, 0), (4, 0), (2, 3), (2, 1)]
    assert convex_hull(triangle) == [(0, 0), (4, 0), (2, 3)]
    assert hull_area(convex_hull(triangle)) == 6.0

    # All points collinear: only the two endpoints survive.
    assert convex_hull([(0, 0), (1, 1), (2, 2), (3, 3)]) == [(0, 0), (3, 3)]
    # Duplicates and tiny inputs.
    assert convex_hull([(1, 1), (1, 1)]) == [(1, 1)]
    assert convex_hull([]) == []

    print("hull of", square, "=", hull)
    print("All tests passed.")
