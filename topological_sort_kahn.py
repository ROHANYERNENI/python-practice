"""Topological sort with Kahn's algorithm.

Given a directed graph as an adjacency dict, return an ordering of the
nodes such that every edge u -> v puts u before v. This is the order you
would run tasks in when each edge means "u must finish before v starts".

Kahn's algorithm repeatedly takes a node with indegree zero (nothing left
blocking it), appends it to the result, and removes its outgoing edges.
If some nodes are never freed, they sit on a cycle and no valid ordering
exists, so we return an empty list.
"""

from collections import deque


def topological_sort(graph):
    # Collect every node, including ones that only appear as neighbours.
    nodes = set(graph)
    for neighbours in graph.values():
        nodes.update(neighbours)

    indegree = {node: 0 for node in nodes}
    for neighbours in graph.values():
        for neighbour in neighbours:
            indegree[neighbour] += 1

    # Sort the starting queue so the output is deterministic.
    ready = deque(sorted(node for node in nodes if indegree[node] == 0))
    order = []

    while ready:
        node = ready.popleft()
        order.append(node)
        for neighbour in graph.get(node, []):
            indegree[neighbour] -= 1
            if indegree[neighbour] == 0:
                ready.append(neighbour)

    if len(order) != len(nodes):
        return []  # a cycle means no valid ordering
    return order


if __name__ == "__main__":
    # Course prerequisites: maths before physics, physics before electronics.
    courses = {
        "maths": ["physics", "statistics"],
        "physics": ["electronics"],
        "statistics": ["machine_learning"],
        "electronics": ["machine_learning"],
        "machine_learning": [],
    }
    order = topological_sort(courses)
    position = {name: i for i, name in enumerate(order)}
    assert len(order) == 5
    for course, unlocks in courses.items():
        for nxt in unlocks:
            assert position[course] < position[nxt]

    assert topological_sort({"a": ["b"], "b": ["a"]}) == []
    assert topological_sort({}) == []
    assert topological_sort({"a": ["b"]}) == ["a", "b"]
    print("course order:", " -> ".join(order))
    print("all tests passed")
