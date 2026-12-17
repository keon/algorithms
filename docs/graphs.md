# Graph algorithms and representations

Import `AdjacencyList`, `AdjacencyMatrix`, `EdgeList` and `DirectedGraph` from
`algorithms.data_structures`. `Graph` and `AdjacencyList` refer to the same class.
The [README](../README.md#graph-representations) shows a complete example.

## Choosing an input

Use `graph.add_vertex(label)` and `graph.add_edge(source, target, weight)` on
the three weighted containers. Labels can be hashable objects and need no
ordering. Use `directed=False` for undirected graphs. The older object-based
`DirectedGraph` uses `add_node(name)` and `add_edge(source, target)` with string
names and unit weights.

- `AdjacencyList` stores one weight per ordered pair. The constructor
  accepts nested dictionaries. `Graph.unweighted` accepts neighbor iterables.
- `AdjacencyMatrix` takes labels in row order. To import existing data, use
  `AdjacencyMatrix.from_matrix(rows, vertices=labels)`. Missing entries are
  `math.inf`, including on the diagonal. A zero entry represents a real edge.
  Use `missing=0` for old matrices that omit zero-cost edges.
- `EdgeList` takes pairs or weighted triples and optional `vertices=labels`.
  Each insertion adds a distinct edge. `iter_edges()` yields an undirected
  edge once. `weighted_neighbors(vertex)` visits both directions.
- Plain dictionaries and the original matrix, edge and vertex-count
  signatures remain available. Wrap a raw matrix or list of edges explicitly
  to use it with algorithms that historically accepted other formats.

Calling `to_adjacency_list()`, `to_adjacency_matrix()` or `to_edge_list()`
preserves direction and vertex order. The first two reject parallel edges
unless the caller supplies `parallel="min"`, `"max"` or `"sum"`. For example,
two arcs of weight 2 and 5 offer a shortest route costing 2, or total flow
capacity 7. Direct shortest-path and flow calls already account for those
different meanings. Repeated insertion in a list or matrix replaces the weight.

## Which algorithms use which information?

All rows in the table accept the four graph objects. Existing functions that
take counts also accept a graph as the first argument with the count and
separate adjacency or edge arguments omitted.

| Task | Entry points and conventions |
|---|---|
| Traversal | `bfs_traverse`, `dfs_traverse` and `dfs_traverse_recursive` visit reachable labels, ignoring weights. |
| Paths | `find_path.find_path`, `find_all_path`, `find_shortest_path` and `is_reachable` follow outgoing edges. Shortest here means fewest hops. |
| Components and closure | `count_components` counts weak components. `is_strongly_connected`, `Kosaraju().kosaraju`, `Tarjan` and `transitive_closure` respect direction. Closure includes zero-length paths. |
| Cycles and ordering | `contains_cycle` respects explicit direction. Use directed acyclic inputs for `topological_sort` and `KahnsSolution().topological_sort` (sources first) or `top_sort` and `top_sort_recursive` (dependencies first). |
| Shortest paths | `dijkstra`, `Dijkstra(graph).dijkstra` and `a_star` require nonnegative weights. A* needs an admissible heuristic. `bellman_ford` and `bellman_ford_paths` accept negative edges and detect reachable negative cycles. `all_pairs_shortest_path` uses Floyd–Warshall. |
| Spanning trees | `prims_minimum_spanning` and `kruskal` use the underlying undirected graph. Both return total weight and require a connected graph when passed a graph object. |
| Undirected structure | `check_bipartite`, `find_all_cliques` and `max_matching` use the underlying undirected graph. |
| Flow | `ford_fulkerson`, `edmonds_karp`, `dinic`, `maximum_flow_bfs` and `maximum_flow_dfs` use nonnegative integral capacities. Pass source and sink labels. The last two default to the first and last vertex. |
| Markov chains | `next_state` and `iterating_markov_chain` interpret outgoing weights as transition probabilities. Each row should sum to one. |
| Cloning | `clone_graph`, `clone_graph1` and `clone_graph2` copy a whole graph including disconnected components. Their older node-based calls copy only the reachable component. |

For matrix results and dense Dijkstra distances, use `list(graph.vertices())`
to translate between labels and positions. The older `Dijkstra(n)` class
treats zero as absent in its mutable raw matrix. Use `Dijkstra(graph)` for
zero-weight edges. Tied paths, matchings and valid traversal orders may vary.

## Custom representations and specialized problems

Implement `GraphLike` with `vertices()` and `neighbors(vertex)` for structural
algorithms. Include sinks and isolated labels. `WeightedGraphLike` adds
`weighted_neighbors(vertex)` yielding destination and weight pairs. Each call
should return a fresh iterable. A `directed` flag is used by cycle detection
and defaults to true. Collecting rows of a matrix takes O(V²) time even for
an algorithm that would take O(V + E) on adjacency lists.

Some modules construct a graph implicitly. Island counting, maze search,
Pacific–Atlantic water flow, building distances and walls and gates take
grids or coordinates. Word ladder takes words, 2-SAT takes clauses, Sudoku
takes a board, and factorization takes an integer. Their domain inputs carry
information that a list of edges alone cannot express.
