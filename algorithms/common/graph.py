"""Weighted adjacency mapping for traversals and shortest paths."""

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
