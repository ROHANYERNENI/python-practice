"""Tarjan's algorithm for strongly connected components (SCCs).

A strongly connected component of a directed graph is a maximal set of
vertices where every vertex can reach every other vertex. Tarjan's
algorithm finds all SCCs in a single depth-first search, in O(V + E)
time, using discovery indices and "lowlink" values: lowlink[v] is the
smallest discovery index reachable from v through its DFS subtree plus
one back edge to a vertex still on the stack. When lowlink[v] equals
the discovery index of v, v is the root of an SCC and the component is
popped off the stack.
"""


def strongly_connected_components(graph):
    """Return the SCCs of a directed graph given as {node: [neighbours]}.

    Nodes that only appear as neighbours are included too. Each component
    is returned as a sorted list; components are ordered by their first
    node so the output is deterministic.
    """
    nodes = set(graph)
    for neighbours in graph.values():
        nodes.update(neighbours)

    index_counter = [0]
    index = {}
    lowlink = {}
    on_stack = set()
    stack = []
    components = []

    def strong_connect(v):
        index[v] = index_counter[0]
        lowlink[v] = index_counter[0]
        index_counter[0] += 1
        stack.append(v)
        on_stack.add(v)

        for w in graph.get(v, []):
            if w not in index:
                strong_connect(w)
                lowlink[v] = min(lowlink[v], lowlink[w])
            elif w in on_stack:
                lowlink[v] = min(lowlink[v], index[w])

        if lowlink[v] == index[v]:
            component = []
            while True:
                w = stack.pop()
                on_stack.discard(w)
                component.append(w)
                if w == v:
                    break
            components.append(sorted(component))

    for v in sorted(nodes, key=str):
        if v not in index:
            strong_connect(v)

    return sorted(components, key=lambda c: str(c[0]))


if __name__ == "__main__":
    # 1 -> 2 -> 3 -> 1 forms one SCC; 3 -> 4 -> 5 -> 4 forms another.
    graph = {1: [2], 2: [3], 3: [1, 4], 4: [5], 5: [4, 6], 6: []}
    result = strongly_connected_components(graph)
    print(result)
    assert result == [[1, 2, 3], [4, 5], [6]]

    # A DAG: every node is its own component.
    dag = {"a": ["b", "c"], "b": ["c"], "c": []}
    assert strongly_connected_components(dag) == [["a"], ["b"], ["c"]]

    # One big cycle, plus a self-loop node and an isolated neighbour.
    cycle = {1: [2], 2: [3], 3: [1, 7], 4: [4]}
    assert strongly_connected_components(cycle) == [[1, 2, 3], [4], [7]]

    assert strongly_connected_components({}) == []
    print("all tests passed")
