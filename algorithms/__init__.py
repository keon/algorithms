"""Pythonic data structures and algorithms for education.

Shared types are available at the top level::

    >>> from algorithms import TreeNode, ListNode, Graph
    >>> from algorithms.data_structures import BinaryHeap, HashTable
    >>> from algorithms.graph import dijkstra
"""

from importlib import import_module
from types import ModuleType
from typing import TYPE_CHECKING

from algorithms.common import Graph, ListNode, TreeNode

if TYPE_CHECKING:
    from algorithms import data_structures as data_structures

__all__ = ["TreeNode", "ListNode", "Graph", "data_structures"]


def __getattr__(name: str) -> ModuleType:
    """Load the container package only when a caller requests it."""
    if name == "data_structures":
        return import_module(".data_structures", __name__)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
