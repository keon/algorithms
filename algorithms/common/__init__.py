"""Compatibility imports for types now defined in algorithms.data_structures.

    >>> from algorithms.common import TreeNode, ListNode, Graph
"""

from .graph import Graph
from .list_node import ListNode
from .tree_node import TreeNode

__all__ = ["TreeNode", "ListNode", "Graph"]
