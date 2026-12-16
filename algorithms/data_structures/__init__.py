"""Shared node types, tree and graph representations and reusable containers.

>>> from algorithms.data_structures import BinaryHeap, ArrayStack
>>> from algorithms.data_structures import Graph, ListNode, TreeNode
"""

from importlib import import_module
from typing import TYPE_CHECKING

__all__ = [
    "AbstractHeap",
    "AbstractQueue",
    "AbstractStack",
    "AdjacencyList",
    "AdjacencyMatrix",
    "AdjacencyTree",
    "ArrayQueue",
    "ArrayStack",
    "ArrayTree",
    "AvlTree",
    "BinaryHeap",
    "BinaryNode",
    "BinaryTreeLike",
    "BST",
    "BTree",
    "DequeLike",
    "DirectedEdge",
    "DirectedGraph",
    "DoublyLinkedListNode",
    "EdgeList",
    "Fenwick_Tree",
    "from_values",
    "Graph",
    "GraphLike",
    "HashTable",
    "HeapFactory",
    "HeapLike",
    "HeapNode",
    "HeapPriorityQueue",
    "iter_nodes",
    "KDTree",
    "LinkedHeap",
    "LinkedListNodeLike",
    "LinkedListQueue",
    "LinkedListStack",
    "ListNode",
    "Node",
    "OrderedStack",
    "PriorityQueue",
    "PriorityQueueNode",
    "QueueLike",
    "QueueNode",
    "queue_values",
    "RandomListNode",
    "RBNode",
    "RBTree",
    "ResizableHashTable",
    "SegmentTree",
    "SegmentTreeRecursive",
    "SeparateChainingHashTable",
    "SinglyLinkedListNode",
    "SqrtDecomposition",
    "StackInput",
    "StackLike",
    "StackNode",
    "stack_values",
    "to_doubly_linked",
    "to_level_order",
    "to_singly_linked",
    "to_tree_node",
    "to_values",
    "TreeInput",
    "TreeNode",
    "tree_root",
    "Trie",
    "Union",
    "WeightedGraphLike",
]

# Resolve each export independently to avoid loading all containers whenever
# a caller imports a single node type.
_MODULES = {
    "AbstractHeap": "heap",
    "AbstractQueue": "queue",
    "AbstractStack": "stack",
    "AdjacencyList": "graph",
    "AdjacencyMatrix": "graph",
    "AdjacencyTree": "tree",
    "ArrayQueue": "queue",
    "ArrayStack": "stack",
    "ArrayTree": "tree",
    "AvlTree": "avl_tree",
    "BinaryHeap": "heap",
    "BinaryNode": "tree",
    "BinaryTreeLike": "tree",
    "BST": "bst",
    "BTree": "b_tree",
    "DequeLike": "queue",
    "DirectedEdge": "graph",
    "DirectedGraph": "graph",
    "DoublyLinkedListNode": "linked_list",
    "EdgeList": "graph",
    "Fenwick_Tree": "fenwick_tree",
    "from_values": "linked_list",
    "Graph": "graph",
    "GraphLike": "graph",
    "HashTable": "hash_table",
    "HeapFactory": "heap",
    "HeapLike": "heap",
    "HeapNode": "heap",
    "HeapPriorityQueue": "priority_queue",
    "iter_nodes": "linked_list",
    "KDTree": "kd_tree",
    "LinkedHeap": "heap",
    "LinkedListNodeLike": "linked_list",
    "LinkedListQueue": "queue",
    "LinkedListStack": "stack",
    "ListNode": "linked_list",
    "Node": "graph",
    "OrderedStack": "ordered_stack",
    "PriorityQueue": "priority_queue",
    "PriorityQueueNode": "priority_queue",
    "QueueLike": "queue",
    "QueueNode": "queue",
    "queue_values": "queue",
    "RandomListNode": "linked_list",
    "RBNode": "red_black_tree",
    "RBTree": "red_black_tree",
    "ResizableHashTable": "hash_table",
    "SegmentTree": "iterative_segment_tree",
    "SegmentTreeRecursive": "segment_tree",
    "SeparateChainingHashTable": "separate_chaining_hash_table",
    "SinglyLinkedListNode": "linked_list",
    "SqrtDecomposition": "sqrt_decomposition",
    "StackInput": "stack",
    "StackLike": "stack",
    "StackNode": "stack",
    "stack_values": "stack",
    "to_doubly_linked": "linked_list",
    "to_level_order": "tree",
    "to_singly_linked": "linked_list",
    "to_tree_node": "tree",
    "to_values": "linked_list",
    "TreeInput": "tree",
    "TreeNode": "tree",
    "tree_root": "tree",
    "Trie": "trie",
    "Union": "union_find",
    "WeightedGraphLike": "graph",
}

if TYPE_CHECKING:
    from .avl_tree import AvlTree
    from .b_tree import BTree
    from .bst import BST
    from .fenwick_tree import Fenwick_Tree
    from .graph import (
        AdjacencyList,
        AdjacencyMatrix,
        DirectedEdge,
        DirectedGraph,
        EdgeList,
        Graph,
        GraphLike,
        Node,
        WeightedGraphLike,
    )
    from .hash_table import HashTable, ResizableHashTable
    from .heap import (
        AbstractHeap,
        BinaryHeap,
        HeapFactory,
        HeapLike,
        HeapNode,
        LinkedHeap,
    )
    from .iterative_segment_tree import SegmentTree
    from .kd_tree import KDTree
    from .linked_list import (
        DoublyLinkedListNode,
        LinkedListNodeLike,
        ListNode,
        RandomListNode,
        SinglyLinkedListNode,
        from_values,
        iter_nodes,
        to_doubly_linked,
        to_singly_linked,
        to_values,
    )
    from .ordered_stack import OrderedStack
    from .priority_queue import HeapPriorityQueue, PriorityQueue, PriorityQueueNode
    from .queue import (
        AbstractQueue,
        ArrayQueue,
        DequeLike,
        LinkedListQueue,
        QueueLike,
        QueueNode,
        queue_values,
    )
    from .red_black_tree import RBNode, RBTree
    from .segment_tree import SegmentTree as SegmentTreeRecursive
    from .separate_chaining_hash_table import (
        SeparateChainingHashTable,
    )
    from .sqrt_decomposition import SqrtDecomposition
    from .stack import (
        AbstractStack,
        ArrayStack,
        LinkedListStack,
        StackInput,
        StackLike,
        StackNode,
        stack_values,
    )
    from .tree import (
        AdjacencyTree,
        ArrayTree,
        BinaryNode,
        BinaryTreeLike,
        TreeInput,
        TreeNode,
        to_level_order,
        to_tree_node,
        tree_root,
    )
    from .trie import Trie
    from .union_find import Union
else:

    def __getattr__(name: str) -> object:
        module_name = _MODULES.get(name)
        if module_name is None:
            # Previously imported submodules were also available as attributes.
            if name in _MODULES.values():
                return import_module(f".{name}", __name__)
            raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

        module = import_module(f".{module_name}", __name__)
        symbol = "SegmentTree" if name == "SegmentTreeRecursive" else name
        value = getattr(module, symbol)
        globals()[name] = value
        return value


def __dir__() -> list[str]:
    return sorted(set(globals()).union(__all__, _MODULES.values()))
