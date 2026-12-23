from random import Random

import pytest

from algorithms.data_structures.avl_tree import AvlTree
from algorithms.data_structures.b_tree import BTree
from algorithms.data_structures.bst import BST
from algorithms.data_structures.fenwick_tree import Fenwick_Tree
from algorithms.data_structures.kd_tree import KDTree
from algorithms.data_structures.linked_list import (
    DoublyLinkedListNode,
    ListNode,
    SinglyLinkedListNode,
)
from algorithms.data_structures.queue import ArrayQueue
from algorithms.data_structures.red_black_tree import RBNode, RBTree
from algorithms.data_structures.stack import ArrayStack
from algorithms.data_structures.veb_tree import VEBTree
from algorithms.linked_list.intersection import intersection
from algorithms.linked_list.is_palindrome import is_palindrome, is_palindrome_dict
from algorithms.linked_list.kth_to_last import (
    Node,
    kth_to_last,
    kth_to_last_dict,
    kth_to_last_eval,
)
from algorithms.linked_list.remove_range import remove_range
from algorithms.map.randomized_set import RandomizedSet as MapSet
from algorithms.set.randomized_set import RandomizedSet
from algorithms.tree import (
    TreeNode,
    bin_tree_to_list,
    binary_tree_paths,
    has_path_sum,
    has_path_sum2,
    has_path_sum3,
    is_symmetric,
    is_symmetric_iterative,
    longest_consecutive,
    max_height,
    min_depth,
    min_height,
    path_sum,
    path_sum2,
    path_sum3,
    reverse,
)
from algorithms.tree.bst_array_to_bst import array_to_bst
from algorithms.tree.bst_closest_value import closest_value
from algorithms.tree.bst_count_left_node import count_left_node
from algorithms.tree.bst_depth_sum import depth_sum
from algorithms.tree.bst_height import height
from algorithms.tree.bst_is_bst import is_bst
from algorithms.tree.bst_iterator import BSTIterator
from algorithms.tree.bst_kth_smallest import Solution, kth_smallest
from algorithms.tree.bst_lowest_common_ancestor import lowest_common_ancestor
from algorithms.tree.bst_num_empty import num_empty
from algorithms.tree.bst_predecessor import predecessor
from algorithms.tree.bst_serialize_deserialize import deserialize, serialize
from algorithms.tree.bst_successor import successor
from algorithms.tree.bst_unique_bst import num_trees
from algorithms.tree.bst_validate_bst import validate_bst
from algorithms.tree.is_subtree import is_subtree
from algorithms.tree.traversal_level_order import level_order
from algorithms.tree.traversal_zigzag import zigzag_level
from algorithms.tree.trie_add_and_search import WordDictionary, WordDictionary2


def test_fenwick_invalid_update():
    tree = Fenwick_Tree([1, 2])
    sums = tree.construct()
    for index in (-1, 2):
        with pytest.raises(IndexError):
            tree.update_bit(sums, index, 1)
    assert tree.get_sum(sums, 1) == 3


def test_linked_list_queries_preserve_links():
    for values in ([0, 1, 0], [0, 1, 2, 0]):
        nodes = [Node(value) for value in values]
        for i, node in enumerate(nodes[:-1]):
            node.next = nodes[i + 1]
        for find in (kth_to_last, kth_to_last_dict, kth_to_last_eval):
            assert find(nodes[0], len(values)) is nodes[0]
            assert find(None, 1) is False
            assert find(nodes[0], 0) is False
        assert is_palindrome(nodes[0]) == (values == values[::-1])
        assert [node.next for node in nodes] == [*nodes[1:], None]
        assert is_palindrome_dict(nodes[0]) == (values == values[::-1])


def test_mirror_and_depth():
    root = TreeNode(0, TreeNode(1, TreeNode(2)), TreeNode(1, None, TreeNode(2)))
    assert is_symmetric(root) and is_symmetric_iterative(root)
    assert longest_consecutive(root) == 3
    root.left.left = None
    assert not is_symmetric(root)
    assert min_depth(None, root) == min_height(root) == 2
    assert max_height(root) == 3
    assert binary_tree_paths(root) == ["0->1", "0->1->2"]
    for has_sum in (has_path_sum, has_path_sum2, has_path_sum3):
        assert has_sum(root, 3)
        assert not has_sum(root, 0)
    for paths in (path_sum, path_sum2, path_sum3):
        assert paths(root, 3) == [[0, 1, 2]]


def test_bst_round_trip_and_traversals():
    assert [num_trees(n) for n in range(5)] == [1, 1, 2, 5, 14]
    values = [-1, 0, 1]
    root = array_to_bst(values)
    assert deserialize(serialize(root)) == root
    assert is_bst(root)
    assert validate_bst(root) == (True, -1, 1)
    assert predecessor(root, root) is root.left
    assert successor(root, root) is root.right
    assert lowest_common_ancestor(root, root.left, root.right) is root
    assert closest_value(root, -0.8) == -1
    assert kth_smallest(root, 2) == 0
    iterator = BSTIterator(root)
    assert [iterator.next() for _ in values] == values
    assert not iterator.has_next()
    assert level_order(root) == [[0], [-1, 1]]
    assert zigzag_level(root) == [[0], [1, -1]]
    reverse(root)
    assert not is_bst(root)
    reverse(root)
    first = bin_tree_to_list(root)
    assert first.right is root and root.left is first
    assert root.right.left is root


@pytest.mark.parametrize("dictionary", [WordDictionary, WordDictionary2])
def test_wildcard_trie(dictionary):
    words = dictionary()
    words.add_word("cat")
    assert words.search(".at")
    assert words.search("ca.")
    assert not words.search("c.")


def test_circular_queue_and_stack_growth():
    queue = ArrayQueue(0)
    stack = ArrayStack(0)
    queue.enqueue(1)
    queue.enqueue(2)
    assert queue.dequeue() == 1
    queue.enqueue(3)
    queue.enqueue(4)
    assert list(queue) == [2, 3, 4]
    for _ in range(3):
        stack.push(queue.dequeue())
    assert [stack.pop() for _ in range(3)] == [4, 3, 2]


def test_red_black_tree_deletion():
    def black_height(node, parent=None):
        if node is None:
            return 1
        assert node.parent is parent
        if node.color:
            assert parent and not parent.color
        left = black_height(node.left, node)
        assert left == black_height(node.right, node)
        return left + (not node.color)

    rng = Random(42)
    tree = RBTree()
    nodes = [RBNode(rng.randrange(20), 1) for _ in range(80)]
    for node in nodes:
        tree.insert(node)
    rng.shuffle(nodes)
    while nodes:
        black_height(tree.root)
        values = sorted(node.val for node in nodes)
        assert [entry["val"] for entry in tree.inorder()] == values
        assert tree.maximum(tree.root).val == values[-1]
        tree.delete(nodes.pop())
    assert tree.root is None


def test_b_tree_removal():
    tree = BTree(2)
    values = list(range(40))
    rng = Random(123)
    rng.shuffle(values)
    for value in values:
        tree.insert_key(value)
    rng.shuffle(values)
    while values:
        tree.remove_key(values.pop())
        assert tree.traverse_tree() == sorted(values)


def test_bst_depth_and_counts():
    tree = BST()
    for value in (2, 1, 3):
        assert tree.insert(value)
    root = tree.get_root()
    assert tree.search(3) and not tree.search(4)
    assert tree.size() == 3
    assert tree.inorder(root) == [1, 2, 3]
    assert tree.preorder(root) == [2, 1, 3]
    assert tree.postorder(root) == [1, 3, 2]
    assert height(root) == 2
    assert count_left_node(root) == 1
    assert num_empty(root) == 4
    assert depth_sum(root, 2) == 10
    assert depth_sum(None, 0) == 0


def test_invalid_bst_ranks():
    for find in (kth_smallest, Solution().kth_smallest):
        for rank in (0, 2):
            with pytest.raises(IndexError):
                find(TreeNode(1), rank)


def test_randomized_set_after_removal():
    for collection, method in [
        (RandomizedSet(), "random_element"),
        (MapSet(), "get_random"),
    ]:
        collection.insert(1)
        collection.insert(2)
        collection.remove(1)
        collection.remove(1)
        assert getattr(collection, method)() == 2


def test_bidirectional_links():
    a, b = DoublyLinkedListNode(0), DoublyLinkedListNode(1)
    a.next, b.prev = b, a
    assert a.next.prev is a and b.next is None and a.prev is None
    assert SinglyLinkedListNode(0).next is None


def test_subtree_search_checks_later_candidates():
    target = TreeNode(2, TreeNode(3))
    root = TreeNode(1, TreeNode(2), target)
    assert is_subtree(root, TreeNode(2, TreeNode(3)))
    assert not is_subtree(root, TreeNode(4))


def test_intersection_uses_node_identity():
    shared = ListNode(7)
    left = ListNode(1, ListNode(2, shared))
    assert intersection(left, ListNode(2, shared)) is shared
    assert intersection(left, ListNode(2, ListNode(7))) is None
    assert intersection(left, None) is None
    assert remove_range(left, 6, 8) is left


def test_veb_matches_set_with_duplicates_and_missing_keys():
    rng = Random(73)
    for size in (1, 2, 8, 32):
        tree = VEBTree(size)
        values = set()
        for _ in range(150):
            key = rng.randrange(size)
            if rng.randrange(2):
                tree.insert(key)
                values.add(key)
            else:
                tree.delete(key)
                values.discard(key)
            assert tree.minimum() == min(values, default=None)
            assert tree.maximum() == max(values, default=None)
            assert tree.member(key) == (key in values)
            assert tree.successor(key) == min(
                (v for v in values if v > key), default=None
            )


def test_balanced_tree_rotations_and_empty_nearest():
    assert KDTree([]).nearest((0, 0)) is None
    for keys in ((3, 1, 2), (1, 3, 2)):
        tree = AvlTree()
        for key in keys:
            tree.insert(key)
        assert tree.node.val == 2
        assert tree.in_order_traverse() == [1, 2, 3]


def test_overwriting_colliding_keys_after_deletion():
    from algorithms.data_structures.hash_table import HashTable, ResizableHashTable
    from algorithms.data_structures.separate_chaining_hash_table import (
        SeparateChainingHashTable,
    )

    for table in (HashTable(2), ResizableHashTable(), SeparateChainingHashTable(1)):
        table[0], table[8] = "first", "second"
        table[8] = "updated"
        assert len(table) == 2 and table[8] == "updated"
        del table[0]
        table[8] = "only"
        assert len(table) == 1 and table[8] == "only"
        table[16] = "new"
        del table[8]
        assert table[8] is None and table[16] == "new"
    table = HashTable(1)
    table[0] = 0
    with pytest.raises(ValueError):
        table[1] = 1


def test_duplicate_union_add_preserves_component():
    from algorithms.data_structures.union_find import Union

    groups = Union()
    groups.add("a")
    groups.add("b")
    groups.unite("a", "b")
    groups.add("a")
    assert groups.root("a") == groups.root("b")
    assert groups.count == 1


def test_invalid_tree_parameters():
    with pytest.raises(ValueError):
        KDTree([()])
    with pytest.raises(ValueError):
        KDTree([(0, 1), (2,)])
    with pytest.raises(ValueError):
        KDTree([(0, 1)]).nearest((1,))
    with pytest.raises(ValueError):
        BTree(1)


def test_recursive_traversals_preserve_an_existing_accumulator():
    from algorithms.tree.traversal_inorder import inorder_rec
    from algorithms.tree.traversal_postorder import postorder_rec
    from algorithms.tree.traversal_preorder import preorder_rec

    for traversal in (inorder_rec, postorder_rec, preorder_rec):
        values = [7]
        assert traversal(None, values) is values
