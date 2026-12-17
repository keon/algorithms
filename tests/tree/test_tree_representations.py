"""Exercise each binary-tree operation against the same shape and node identities."""

from dataclasses import dataclass

import pytest

from algorithms.data_structures import (
    BST,
    AdjacencyTree,
    ArrayTree,
    AvlTree,
    RBNode,
    RBTree,
    TreeNode,
    to_level_order,
    to_tree_node,
    tree_root,
)
from algorithms.tree import (
    DeepestLeft,
    bin_tree_to_list,
    binary_tree_paths,
    bottom_view,
    find_deepest_left,
    has_path_sum,
    has_path_sum2,
    has_path_sum3,
    inorder,
    inorder_rec,
    is_balanced,
    is_same_tree,
    is_subtree,
    is_symmetric,
    is_symmetric_iterative,
    lca,
    left_view,
    level_order,
    longest_consecutive,
    max_height,
    max_path_sum,
    min_depth,
    min_height,
    path_sum,
    path_sum2,
    path_sum3,
    postorder,
    postorder_rec,
    preorder,
    preorder_rec,
    reverse,
    right_view,
    top_view,
    tree_print,
    zigzag_level,
)
from algorithms.tree.bst_array_to_bst import array_to_bst
from algorithms.tree.bst_closest_value import closest_value
from algorithms.tree.bst_count_left_node import count_left_node
from algorithms.tree.bst_delete_node import Solution as Delete
from algorithms.tree.bst_depth_sum import depth_sum, recur_depth_sum
from algorithms.tree.bst_height import height
from algorithms.tree.bst_is_bst import is_bst
from algorithms.tree.bst_iterator import BSTIterator
from algorithms.tree.bst_kth_smallest import Solution as Rank
from algorithms.tree.bst_kth_smallest import kth_smallest
from algorithms.tree.bst_lowest_common_ancestor import lowest_common_ancestor
from algorithms.tree.bst_num_empty import num_empty
from algorithms.tree.bst_predecessor import predecessor
from algorithms.tree.bst_serialize_deserialize import deserialize, serialize
from algorithms.tree.bst_successor import successor
from algorithms.tree.bst_validate_bst import validate_bst

VALUES = [4, 2, 6, 1, 3, 5, 7]
SORTED = sorted(VALUES)


def search_tree(kind, values):
    tree = kind()
    for value in values:
        tree.insert(RBNode(value, 1) if kind is RBTree else value)
    return tree


@dataclass
class ForeignNode:
    """Structural compatibility includes nodes that evaluate to false."""

    val: int
    left: "ForeignNode | None" = None
    right: "ForeignNode | None" = None

    def __bool__(self):
        return False


@pytest.fixture(
    params=[TreeNode, ArrayTree, AdjacencyTree, BST, AvlTree, RBTree, ForeignNode]
)
def tree(request):
    kind = request.param
    if kind is TreeNode:
        return array_to_bst(SORTED)
    if kind is ArrayTree:
        return ArrayTree(VALUES)
    if kind is AdjacencyTree:
        return AdjacencyTree.from_tree(array_to_bst(SORTED))
    if kind is ForeignNode:
        return ForeignNode(
            4,
            ForeignNode(2, ForeignNode(1), ForeignNode(3)),
            ForeignNode(6, ForeignNode(5), ForeignNode(7)),
        )
    return search_tree(kind, VALUES)


def test_traversals(tree):
    assert to_level_order(tree) == VALUES
    assert inorder(tree) == inorder_rec(tree) == BST().inorder(tree) == SORTED
    assert (
        preorder(tree)
        == preorder_rec(tree)
        == BST().preorder(tree)
        == [4, 2, 1, 3, 6, 5, 7]
    )
    assert (
        postorder(tree)
        == postorder_rec(tree)
        == BST().postorder(tree)
        == [1, 3, 2, 5, 7, 6, 4]
    )
    assert level_order(tree) == [[4], [2, 6], [1, 3, 5, 7]]
    assert zigzag_level(tree) == [[4], [6, 2], [1, 3, 5, 7]]
    assert tree_print(tree) == [
        "4 -> 2 -> 6",
        "2 -> 1 -> 3",
        "6 -> 5 -> 7",
        "1",
        "3",
        "5",
        "7",
    ]


def test_views_and_metrics(tree):
    assert left_view(tree) == [4, 2, 1]
    assert right_view(tree) == [4, 6, 7]
    assert top_view(tree) == [1, 2, 4, 6, 7]
    assert bottom_view(tree) == [1, 2, 5, 6, 7]
    assert height(tree) == max_height(tree) == 3
    assert min_height(tree) == min_depth(tree) == min_depth(None, tree) == 3
    assert count_left_node(tree) == 3
    assert num_empty(tree) == 8
    assert depth_sum(tree) == recur_depth_sum(tree, 1) == 68
    assert is_balanced(tree)
    assert not is_symmetric(tree) and not is_symmetric_iterative(tree)
    assert is_subtree(tree, ArrayTree([2, 1, 3]))
    assert not is_subtree(tree, TreeNode(2))
    assert is_same_tree(tree, AdjacencyTree.from_tree(ArrayTree(VALUES)))


def test_paths(tree):
    assert binary_tree_paths(tree) == ["4->2->1", "4->2->3", "4->6->5", "4->6->7"]
    assert longest_consecutive(tree) == 2
    assert max_path_sum(tree) == 22
    for contains in (has_path_sum, has_path_sum2, has_path_sum3):
        assert contains(tree, 9)
        assert not contains(tree, 6)  # a prefix, not a root-to-leaf path
    for paths in (path_sum, path_sum2, path_sum3):
        assert paths(tree, 15) == [[4, 6, 5]]
        assert paths(tree, 6) == []


def test_node_identity_and_missing_targets(tree):
    root = tree_root(tree)
    first = root.left.left
    third = root.left.right
    result = DeepestLeft()
    find_deepest_left(tree, False, 0, result)
    assert result.Node is first and result.depth == 2
    assert predecessor(tree, root) is third
    assert successor(tree, root) is root.right.left
    assert predecessor(tree, first) is None
    assert successor(tree, root.right.right) is None
    for ancestor in (lca, lowest_common_ancestor):
        assert ancestor(tree, first, third) is root.left
        assert ancestor(tree, first, first) is first
        assert ancestor(tree, root, first) is root
        assert ancestor(tree, first, TreeNode(8)) is None
    assert lca(tree, first, TreeNode(1)) is None


def test_search_and_serialization(tree):
    assert validate_bst(tree) == (True, 1, 7)
    assert is_bst(tree)
    assert closest_value(tree, 2.8) == 3
    iterator = BSTIterator(tree)
    assert [iterator.next() for _ in VALUES] == SORTED
    assert not iterator.has_next()
    for rank in (kth_smallest, Rank().kth_smallest):
        assert [rank(tree, i) for i in SORTED] == SORTED
        for bad in (0, 8):
            with pytest.raises(IndexError):
                rank(tree, bad)
    encoded = serialize(tree)
    assert encoded == "4 2 1 # # 3 # # 6 5 # # 7 # #"
    assert is_same_tree(deserialize(encoded), tree)


def test_reverse_ownership(tree):
    result = reverse(tree)
    if isinstance(tree, TreeNode):
        assert result is None
        result = tree
    else:
        assert to_level_order(tree) == VALUES
    assert to_level_order(result) == [4, 6, 2, 7, 5, 3, 1]


def test_list_links_and_ownership(tree):
    first = tree_root(tree).left.left
    current = bin_tree_to_list(tree)
    if isinstance(tree, TreeNode):
        assert current is first
    else:
        assert to_level_order(tree) == VALUES
    previous = None
    for key in SORTED:
        assert current.val == key and current.left is previous
        previous, current = current, current.right
    assert current is None


def test_delete_root(tree):
    result = Delete().delete_node(tree, 4)
    assert inorder(result) == [1, 2, 3, 5, 6, 7]
    if isinstance(tree, (BST, AvlTree, RBTree)):
        assert tree.root is result
    elif not isinstance(tree, TreeNode):
        assert to_level_order(tree) == VALUES


@pytest.mark.parametrize(
    "tree", [None, ArrayTree(), AdjacencyTree(None, {}), BST(), AvlTree(), RBTree()]
)
def test_empty_tree(tree):
    assert tree_root(tree) is None
    assert to_level_order(tree) == inorder(tree) == tree_print(tree) == []
    assert serialize(tree) == "#"
    assert is_same_tree(tree, None) and is_subtree(tree, None)
    assert not is_subtree(tree, TreeNode())
    assert is_bst(tree) and validate_bst(tree) == (True, None, None)
    assert is_balanced(tree) and is_symmetric(tree) and is_symmetric_iterative(tree)
    assert min_depth(root=tree) == min_height(tree) == max_height(tree) == 0
    assert max_path_sum(tree) == float("-inf")
    assert not BSTIterator(tree).has_next()
    with pytest.raises(ValueError, match="empty tree"):
        closest_value(tree, 1)
    assert Delete().delete_node(tree, 0) is None
    assert reverse(tree) is bin_tree_to_list(tree) is None


@pytest.mark.parametrize("kind", [BST, AvlTree, RBTree])
def test_reading_native_subtrees(kind):
    tree = search_tree(kind, VALUES)
    assert tree_root(tree) is tree.root
    assert inorder(tree.root.left) == [1, 2, 3]
    assert is_same_tree(tree.root.right, ArrayTree([6, 5, 7]))
    snapshot = to_tree_node(tree)
    assert snapshot is not tree.root
    reverse(snapshot)
    assert inorder(tree) == SORTED
