"""Explicit vertices and directed edges for object-based algorithms.

The graph stores O(V + E) objects. Appending an edge takes amortized O(1) time
with expected constant-time name lookup.

>>> graph = DirectedGraph({"s": ["t"]})
>>> list(graph.neighbors("s"))
['t']
"""

from __future__ import annotations

from collections.abc import Iterator

from .conversions import Conversions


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


class DirectedGraph(Conversions[str]):
    """A directed graph storing nodes, edges and an adjacency list."""

    directed = True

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

    def vertices(self) -> Iterator[str]:
        return iter(self._by_name)

    def neighbors(self, vertex: str) -> Iterator[str]:
        node = self._by_name.get(vertex)
        if node is not None:
            for neighbor in self.adjacency_list[node]:
                yield neighbor.name

    def weighted_neighbors(self, vertex: str) -> Iterator[tuple[str, float]]:
        for neighbor in self.neighbors(vertex):
            yield neighbor, 1
