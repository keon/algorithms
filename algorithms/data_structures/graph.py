"""Graph representations for traversal, shortest paths and connectivity.

Graph is a weighted adjacency mapping. DirectedGraph stores explicit Node
and DirectedEdge objects for algorithms that need them.
"""

from __future__ import annotations

from collections.abc import Iterator, Mapping
from dataclasses import dataclass, field


@dataclass
class Graph(Mapping[str, dict[str, float]]):
    """A weighted directed graph using adjacency dict representation.

    Supports weighted/unweighted and directed/undirected graphs. The
    graph is stored as ``{node: {neighbor: weight}}``. For unweighted
    graphs, use the :meth:`unweighted` factory or set weights to 1.

    Attributes:
        adj: Adjacency dict mapping each node to ``{neighbor: weight}``.
        directed: Whether this is a directed graph.

    Examples:
        >>> g = Graph({"a": {"b": 1, "c": 4}, "b": {"c": 2}})
        >>> g.adj["a"]
        {'b': 1, 'c': 4}

        >>> g = Graph.unweighted({"a": ["b", "c"], "b": ["c"]})
        >>> g.adj["a"]
        {'b': 1, 'c': 1}
    """

    adj: dict[str, dict[str, float]] = field(default_factory=dict)
    directed: bool = True

    def __getitem__(self, node: str) -> dict[str, float]:
        return self.adj[node]

    def __iter__(self) -> Iterator[str]:
        return iter(self.adj)

    def __len__(self) -> int:
        return len(self.adj)

    @classmethod
    def unweighted(cls, adj: dict[str, list[str]], directed: bool = True) -> Graph:
        """Create a graph from an unweighted adjacency list.

        Args:
            adj: Mapping of node to list of neighbors.
            directed: Whether edges are one-directional.

        Returns:
            A Graph with all edge weights set to 1.

        Examples:
            >>> g = Graph.unweighted({"a": ["b", "c"], "b": ["c"]})
            >>> g.adj["b"]
            {'c': 1}
        """
        graph = cls(adj={node: {} for node in adj}, directed=directed)
        for node, neighbors in adj.items():
            for neighbor in neighbors:
                graph.add_edge(node, neighbor)
        return graph

    def nodes(self) -> set[str]:
        """Return all nodes in the graph.

        Returns:
            Set of all node identifiers, including nodes that only
            appear as neighbors.

        Examples:
            >>> g = Graph({"a": {"b": 1}})
            >>> sorted(g.nodes())
            ['a', 'b']
        """
        all_nodes: set[str] = set(self.adj.keys())
        for neighbors in self.adj.values():
            all_nodes.update(neighbors.keys())
        return all_nodes

    def add_edge(self, source: str, target: str, weight: float = 1) -> None:
        """Add an edge to the graph.

        For undirected graphs, the reverse edge is also added.

        Args:
            source: Source node.
            target: Target node.
            weight: Edge weight (default 1).

        Examples:
            >>> g = Graph()
            >>> g.add_edge("a", "b", 5)
            >>> g.adj["a"]["b"]
            5
        """
        if source not in self.adj:
            self.adj[source] = {}
        self.adj[source][target] = weight
        if not self.directed:
            if target not in self.adj:
                self.adj[target] = {}
            self.adj[target][source] = weight


class Node:
    """A node (vertex) in a graph."""

    def __init__(self, name: str) -> None:
        self.name = name

    @staticmethod
    def get_name(obj: object) -> str:
        """Return the name of *obj* whether it is a Node or a string.

        Args:
            obj: A Node instance or a string.

        Returns:
            The string name.
        """
        if isinstance(obj, Node):
            return obj.name
        if isinstance(obj, str):
            return obj
        return ""

    def __eq__(self, obj: object) -> bool:
        return self.name == self.get_name(obj)

    def __repr__(self) -> str:
        return self.name

    def __hash__(self) -> int:
        return hash(self.name)

    def __ne__(self, obj: object) -> bool:
        return self.name != self.get_name(obj)

    def __lt__(self, obj: object) -> bool:
        return self.name < self.get_name(obj)

    def __le__(self, obj: object) -> bool:
        return self.name <= self.get_name(obj)

    def __gt__(self, obj: object) -> bool:
        return self.name > self.get_name(obj)

    def __ge__(self, obj: object) -> bool:
        return self.name >= self.get_name(obj)

    def __bool__(self) -> bool:
        return bool(self.name)


class DirectedEdge:
    """A directed edge connecting two nodes."""

    def __init__(self, node_from: Node, node_to: Node) -> None:
        self.source = node_from
        self.target = node_to

    def __eq__(self, obj: object) -> bool:
        if isinstance(obj, DirectedEdge):
            return obj.source == self.source and obj.target == self.target
        return False

    def __repr__(self) -> str:
        return f"({self.source} -> {self.target})"


class DirectedGraph:
    """A directed graph storing nodes, edges and an adjacency list."""

    def __init__(self, load_dict: dict[str, list[str]] | None = None) -> None:
        """Build a directed graph, optionally from a dictionary.

        Args:
            load_dict: Optional adjacency dict ``{vertex: [neighbours]}``.
        """
        if load_dict is None:
            load_dict = {}
        self.nodes: list[Node] = []
        self._by_name: dict[str, Node] = {}
        self.edges: list[DirectedEdge] = []
        self.adjacency_list: dict[Node, list[Node]] = {}

        if load_dict and isinstance(load_dict, dict):
            for vertex in load_dict:
                self.add_node(vertex)
                for neighbor in load_dict[vertex]:
                    self.add_edge(vertex, neighbor)

    def add_node(self, node_name: str) -> Node:
        """Add a named node (or return it if it already exists).

        Args:
            node_name: Name of the node.

        Returns:
            The Node instance.
        """
        if node_name not in self._by_name:
            node = Node(node_name)
            self._by_name[node_name] = node
            self.nodes.append(node)
            self.adjacency_list[node] = []
        return self._by_name[node_name]

    def add_edge(self, node_name_from: str, node_name_to: str) -> None:
        """Add a directed edge between two named nodes.

        Args:
            node_name_from: Source node name.
            node_name_to: Target node name.
        """
        node_from = self.add_node(node_name_from)
        node_to = self.add_node(node_name_to)
        self.edges.append(DirectedEdge(node_from, node_to))
        self.adjacency_list[node_from].append(node_to)
