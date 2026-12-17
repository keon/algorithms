"""Pythonic data structures and algorithms for education.

Shared types are available at the top level::

    >>> from algorithms import TreeNode, ListNode, Graph
    >>> from algorithms.data_structures import BinaryHeap, HashTable
    >>> from algorithms.graph import dijkstra
"""

from importlib import import_module
from typing import TYPE_CHECKING

__all__ = ["TreeNode", "ListNode", "Graph", "data_structures"]

if TYPE_CHECKING:
    from algorithms import common as common
    from algorithms import data_structures as data_structures
    from algorithms.data_structures import Graph, ListNode, TreeNode
else:

    def __getattr__(name: str) -> object:
        """Resolve shared types on first use without importing unrelated containers."""
        if name in {"common", "data_structures"}:
            return import_module(f".{name}", __name__)
        if name not in __all__:
            raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
        value = getattr(import_module(".data_structures", __name__), name)
        globals()[name] = value
        return value


def __dir__() -> list[str]:
    return sorted(set(globals()).union(__all__))
