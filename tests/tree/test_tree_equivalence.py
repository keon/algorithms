"""Round trips, ordering guarantees and balanced-tree mutation checks."""

from random import Random

import pytest

from algorithms.data_structures import (
    BST,
    AdjacencyTree,
    ArrayTree,
    AvlTree,
    BTree,
    RBNode,
    RBTree,
    TreeNode,
    to_level_order,
    to_tree_node,
)
from algorithms.tree import (
    binary_tree_paths,
    construct_tree,
    construct_tree_util,
    inorder,
    is_balanced,
    is_same_tree,
    is_subtree,
    is_symmetric,
    is_symmetric_iterative,
    lca,
    max_height,
    max_path_sum,
    min_depth,
    min_height,
    path_sum,
    path_sum2,
    path_sum3,
    postorder,
    preorder,
    reverse,
    tree_print,
)
from algorithms.tree.bst_array_to_bst import array_to_bst
from algorithms.tree.bst_delete_node import Solution as Delete
from algorithms.tree.bst_is_bst import is_bst
from algorithms.tree.bst_serialize_deserialize import deserialize, serialize
from algorithms.tree.bst_unique_bst import num_trees
from algorithms.tree.bst_validate_bst import validate_bst
from algorithms.tree.trie_add_and_search import WordDictionary, WordDictionary2


def test_sparse_and_repeated_values():
    compact = ArrayTree([0, -1, -1, None, 0, 0])
    edges = AdjacencyTree(
        9,
        {
            9: (0, 2, 3),
            3: (-1, 0, None),
            0: (0, None, None),
            2: (-1, None, 1),
            1: (0, None, None),
        },
    )
    assert edges.node(1) is not edges.node(0)
    assert lca(edges, edges.node(1), edges.node(0)) is edges.root
    assert compact.node(3) is None
    for tree in (compact, edges, to_tree_node(edges)):
        assert is_same_tree(tree, compact)
        assert is_symmetric(tree) and is_symmetric_iterative(tree)
        assert not is_bst(tree)
        assert validate_bst(tree) == (False, -1, 0)
        assert is_subtree(tree, ArrayTree([-1, None, 0]))
        assert not is_subtree(tree, ArrayTree([-1, 0, 0]))
        assert binary_tree_paths(tree) == ["0->-1->0"] * 2
        for paths in (path_sum, path_sum2, path_sum3):
            assert paths(tree, -1) == [[0, -1, 0]] * 2
    assert tree_print({"a": ["b", "c"]}) == ["a -> b -> c"]


def test_skewed_indexing_preserves_child_sides():
    compact = ArrayTree([-1, None, -2, -3])
    heap = ArrayTree([-1, None, -2, None, None, -3], heap_indexed=True)
    assert compact.root.right.left is compact.node(3)
    assert heap.root.right.left is heap.node(5)
    for tree in (compact, heap, AdjacencyTree.from_tree(heap), to_tree_node(heap)):
        assert to_level_order(tree) == [-1, None, -2, -3]
        assert min_depth(tree) == min_height(tree) == max_height(tree) == 3
        assert max_path_sum(tree) == -1
        assert not is_balanced(tree)
        assert validate_bst(tree) == (False, -3, -1)


@pytest.mark.parametrize("values", [[0, 0], [0, None, 0], [2, 1, 3, None, 2]])
def test_strict_ordering(values):
    for tree in (ArrayTree(values), AdjacencyTree.from_tree(ArrayTree(values))):
        assert not is_bst(tree)
        assert validate_bst(tree) == (False, min(inorder(tree)), max(inorder(tree)))


def test_invalid_representations():
    with pytest.raises(ValueError, match="parent"):
        ArrayTree([1, None, None, 2])
    with pytest.raises(ValueError, match="parent"):
        ArrayTree([1, None, 2, 3], heap_indexed=True)
    with pytest.raises(ValueError, match="Unknown"):
        AdjacencyTree(0, {0: (1, None, 2)})
    with pytest.raises(ValueError, match="Cycle"):
        AdjacencyTree(0, {0: (1, None, 0)})
    with pytest.raises(ValueError, match="shared"):
        AdjacencyTree(0, {0: (1, 1, 1), 1: (2, None, None)})
    with pytest.raises(ValueError, match="Unreachable"):
        AdjacencyTree(0, {0: (0, None, None), 1: (1, None, None)})
    with pytest.raises(TypeError, match="binary node"):
        inorder(BTree(2))
    for data in ("", "# #", "0 #", "1 # # 2", "x # #"):
        with pytest.raises(ValueError):
            deserialize(data)


def test_construction_is_independent_of_prior_calls():
    assert construct_tree([], [], 0) == []
    for size in (7, 3, 1, 15):
        expected = list(range(size))
        source = AdjacencyTree.from_tree(array_to_bst(expected))
        pre, post = preorder(source), postorder(source)
        root = construct_tree_util(pre, post, 0, size - 1, size)
        assert is_same_tree(root, source)
        assert construct_tree(pre, post, size) == expected
    right = construct_tree_util(pre, post, 7, 13, size)
    assert is_same_tree(right, source.root.right)
    for pre, post in (([1], []), ([1, 2], [2, 1]), ([1, 2, 3], [2, 1, 3])):
        with pytest.raises(ValueError):
            construct_tree(pre, post, len(pre))
    assert num_trees(5) == 42
    with pytest.raises(ValueError):
        num_trees(-1)


def test_word_dictionary_representations_agree():
    for kind in (WordDictionary, WordDictionary2):
        words = kind()
        assert not words.search("")
        for word in ("", "a", "a", "bee", "bay"):
            words.add_word(word)
        for pattern in ("", ".", "a", "b..", "..y", "bee", ".e."):
            assert words.search(pattern)
        for pattern in ("..", "bay.", "b.a"):
            assert not words.search(pattern)


def test_random_shape_round_trips():
    rng = Random(739)
    for _ in range(50):
        root = TreeNode(rng.randrange(-2, 3))
        slots = [(root, "left"), (root, "right")]
        for _ in range(rng.randrange(40)):
            parent, side = slots.pop(rng.randrange(len(slots)))
            child = TreeNode(rng.randrange(-2, 3))
            setattr(parent, side, child)
            slots.extend([(child, "left"), (child, "right")])
        array = ArrayTree.from_tree(root)
        edges = AdjacencyTree.from_tree(array)
        for tree in (array, edges, to_tree_node(edges), deserialize(serialize(edges))):
            assert is_same_tree(tree, root)
            assert preorder(tree) == preorder(root)
            assert postorder(tree) == postorder(root)
            assert min_depth(tree) == min_height(root)
            assert is_bst(tree) == validate_bst(root)[0]
        assert inorder(reverse(edges)) == inorder(root)[::-1]


def check_avl(tree):
    if tree.root is None:
        assert (tree.height, tree.balance) == (-1, 0)
        return -1
    left = check_avl(tree.root.left_tree)
    right = check_avl(tree.root.right_tree)
    assert tree.balance == left - right
    assert abs(tree.balance) <= 1
    assert tree.height == 1 + max(left, right)
    return tree.height


def check_red_black(node, parent=None):
    if node is None:
        return 1
    assert node.parent is parent
    if parent is None or parent.color:
        assert not node.color
    left = check_red_black(node.left, node)
    right = check_red_black(node.right, node)
    assert left == right
    return left + (not node.color)


@pytest.mark.parametrize("kind", [BST, AvlTree, RBTree])
def test_random_search_tree_updates(kind):
    rng = Random(173)
    tree = kind()
    expected = set()
    for _ in range(3):
        keys = rng.sample(range(-40, 40), 50)
        for key in keys:
            tree.insert(RBNode(key, 1) if kind is RBTree else key)
            expected.add(key)
            assert inorder(tree) == sorted(expected)
            if kind is AvlTree:
                check_avl(tree)
            if kind is RBTree:
                check_red_black(tree.root)
        rng.shuffle(keys)
        for key in [100, *keys]:
            expected.discard(key)
            assert Delete().delete_node(tree, key) is tree.root
            assert inorder(tree) == sorted(expected)
            assert is_bst(tree)
            if kind is AvlTree:
                check_avl(tree)
            if kind is RBTree:
                check_red_black(tree.root)
        assert tree.root is None


def test_deep_indexed_chain_without_dense_padding():
    # A compact array needs only two slots per new node on a one-sided path.
    size = 2000
    slots = [0]
    for value in range(1, size):
        slots.extend((None, value))
    edges = AdjacencyTree.from_tree(ArrayTree(slots))
    assert max_height(edges) == min_height(edges) == size
    assert inorder(edges) == list(range(size))
    assert to_level_order(deserialize(serialize(edges))) == slots
    assert to_level_order(to_tree_node(edges)) == slots


@pytest.mark.parametrize("kind", [RBTree, AvlTree])
def test_balanced_subtree_mutations_are_detached(kind):
    tree = kind()
    for key in (0, -1, 1):
        tree.insert(RBNode(key, 1) if kind is RBTree else key)
    assert inorder(reverse(tree.root)) == [1, 0, -1]
    assert inorder(Delete().delete_node(tree.root, 0)) == [-1, 1]
    assert to_level_order(tree) == [0, -1, 1]
    assert tree.root.left.val == -1
