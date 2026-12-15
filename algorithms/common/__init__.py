"""Shared data types used across all algorithm categories.

Use these types for weighted adjacency mappings, singly linked lists and
binary trees. Specialized algorithms document their own input formats.

    >>> from algorithms.common import TreeNode, ListNode, Graph
"""

from algorithms.common.graph import Graph
from algorithms.common.list_node import ListNode
from algorithms.common.tree_node import TreeNode

__all__ = ["TreeNode", "ListNode", "Graph"]
