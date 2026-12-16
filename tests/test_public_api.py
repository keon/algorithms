"""Consumer examples. CI also runs this file against the installed wheel."""

from algorithms import Graph, ListNode, TreeNode, common, data_structures
from algorithms.common.graph import Graph as OldGraph
from algorithms.common.list_node import ListNode as OldListNode
from algorithms.common.tree_node import TreeNode as OldTreeNode
from algorithms.data_structures import (
    BST,
    AdjacencyList,
    AdjacencyMatrix,
    EdgeList,
    SinglyLinkedListNode,
    WeightedGraphLike,
)
from algorithms.data_structures.bst import Node as BSTNode
from algorithms.data_structures.graph import Graph as AdjacencyGraph
from algorithms.data_structures.linked_list import ListNode as LinkedListNode
from algorithms.data_structures.tree import TreeNode as BinaryTreeNode
from algorithms.graph import (
    bellman_ford,
    bfs_traverse,
    dfs_traverse,
    dfs_traverse_recursive,
    dijkstra,
)
from algorithms.linked_list import is_sorted, merge_two_list, reverse_list
from algorithms.linked_list.intersection import Node as IntersectionNode
from algorithms.linked_list.merge_two_list import Node as MergeNode
from algorithms.linked_list.partition import Node as PartitionNode
from algorithms.linked_list.partition import partition
from algorithms.tree import TreeNode as TreeExport
from algorithms.tree import inorder
from algorithms.tree.bst_depth_sum import depth_sum
from algorithms.tree.bst_kth_smallest import Node as RankNode
from algorithms.tree.traversal_inorder import Node as InorderNode
from algorithms.tree.traversal_postorder import Node as PostorderNode
from algorithms.tree.traversal_preorder import Node as PreorderNode
from algorithms.tree.tree import TreeNode as OldTreeExport


def test_shared_type_exports() -> None:
    assert Graph is data_structures.Graph is AdjacencyGraph is common.Graph is OldGraph
    assert ListNode is data_structures.ListNode is LinkedListNode
    assert ListNode is common.ListNode is OldListNode
    assert TreeNode is data_structures.TreeNode is BinaryTreeNode
    assert TreeNode is common.TreeNode is OldTreeNode
    assert TreeNode is TreeExport is OldTreeExport


def test_graph_consumers() -> None:
    graph = Graph.unweighted({"s": ["t"]})
    assert bfs_traverse(graph, "s") == {"s", "t"}
    assert dfs_traverse(graph, "s") == {"s", "t"}
    assert dfs_traverse_recursive(graph, "s") == {"s", "t"}
    assert dijkstra(graph, "s", "t") == (1, ["s", "t"])
    assert bellman_ford(graph, "s")
    undirected = Graph.unweighted({"s": ["t"]}, directed=False)
    assert dijkstra(undirected, "t", "s") == (1, ["t", "s"])
    graph.add_edge("t", "u", 2.5)
    assert dijkstra(graph, "s", "u") == (3.5, ["s", "t", "u"])
    assert bfs_traverse({"a": ["b"]}, "a") == {"a", "b"}


def test_graph_representations() -> None:
    edges = EdgeList([(2, 0, 0), (0, 1, 3)], vertices=[0, 1, 2, 3])
    graph: AdjacencyList[int] = edges.to_adjacency_list()
    matrix: AdjacencyMatrix[int] = graph.to_adjacency_matrix()
    views: list[WeightedGraphLike[int]] = [edges, graph, matrix]
    for view in views:
        assert dijkstra(view, 2, 0) == (0, [2, 0])
        assert bfs_traverse(view, 2) == {0, 1, 2}
        assert bellman_ford(view, 2)


def test_list_consumers() -> None:
    left = ListNode(1, ListNode(3))
    right = SinglyLinkedListNode(value=2)
    right.next = SinglyLinkedListNode(4)
    assert is_sorted(right)
    right.value = 5
    assert right.val == 5 and not is_sorted(right)
    right.val = 2
    assert right.value == 2
    merged = merge_two_list(left, right)
    assert merged is left and left.next is right
    assert is_sorted(merged)
    reversed_head = reverse_list(merged)
    assert reversed_head is not None and reversed_head.val == 4
    assert left.next is None


def test_legacy_constructors() -> None:
    assert BSTNode(data=1).val == 1
    for node_type in (RankNode, InorderNode, PostorderNode, PreorderNode):
        left = node_type(val=1)
        right = node_type(val=1)
        assert len({left, right}) == 2
        assert inorder(TreeNode(2, left, right)) == [1, 2, 1]
    assert ListNode().value == 0
    assert IntersectionNode().value is None
    assert MergeNode(x="a").value == "a"
    assert MergeNode(x=1) != MergeNode(x=1)
    head = PartitionNode("5")
    tail = ListNode(2)
    head.next = ListNode(1, tail)
    partition(head, 3)
    assert head.next.next is tail and tail.next is None
    assert (head.val, head.next.val, tail.val) == (1, 2, 5)


def test_tree_consumers() -> None:
    root = TreeNode(2, TreeNode(1), TreeNode(3))
    assert depth_sum(root, 2) == 10
    bst = BST()
    for value in (2, 1, 3):
        bst.insert(value)
    assert inorder(bst.root) == [1, 2, 3]
    assert depth_sum(bst.root, 2) == 10
    assert bst.root is not None
    bst.root.data = 5
    assert bst.root.val == 5


if __name__ == "__main__":
    test_shared_type_exports()
    test_graph_consumers()
    test_graph_representations()
    test_list_consumers()
    test_legacy_constructors()
    test_tree_consumers()
