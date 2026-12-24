"""Consumer examples. CI also runs this file against the installed wheel."""

from collections import deque
from decimal import Decimal
from typing import TYPE_CHECKING

from algorithms import Graph, ListNode, TreeNode, common, data_structures
from algorithms.array import (
    Interval,
    flatten,
    flatten_iter,
    josephus,
    merge_intervals,
    move_zeros,
    n_sum,
    top_1,
)
from algorithms.backtracking import find_words, permute, permute_iter
from algorithms.common.graph import Graph as OldGraph
from algorithms.common.list_node import ListNode as OldListNode
from algorithms.common.tree_node import TreeNode as OldTreeNode
from algorithms.data_structures import (
    BST,
    AdjacencyList,
    AdjacencyMatrix,
    AdjacencyTree,
    ArrayQueue,
    ArrayStack,
    ArrayTree,
    AvlTree,
    BinaryHeap,
    BinaryNode,
    BinaryTreeLike,
    BTree,
    DequeLike,
    DoublyLinkedListNode,
    EdgeList,
    Fenwick_Tree,
    HeapFactory,
    HeapLike,
    HeapPriorityQueue,
    LinkedHeap,
    LinkedListNodeLike,
    LinkedListQueue,
    LinkedListStack,
    OrderedStack,
    PriorityQueue,
    QueueLike,
    RandomListNode,
    RBNode,
    RBTree,
    SegmentTree,
    SegmentTreeRecursive,
    SinglyLinkedListNode,
    StackLike,
    TreeInput,
    Trie,
    WeightedGraphLike,
    from_values,
    queue_values,
    stack_values,
    to_doubly_linked,
    to_level_order,
    to_singly_linked,
    to_tree_node,
    to_values,
    tree_root,
)
from algorithms.data_structures.bst import Node as BSTNode
from algorithms.data_structures.graph import Graph as AdjacencyGraph
from algorithms.data_structures.linked_list import ListNode as LinkedListNode
from algorithms.data_structures.tree import TreeNode as BinaryTreeNode
from algorithms.graph import (
    Dijkstra,
    KahnsSolution,
    Node,
    Tarjan,
    a_star,
    bellman_ford,
    bfs_traverse,
    clone_graph,
    contains_cycle,
    dfs_traverse,
    dfs_traverse_recursive,
    dijkstra,
    dinic,
    find_all_path,
    find_shortest_path,
    iterating_markov_chain,
    max_matching,
    maximum_flow_bfs,
    next_state,
    prims_minimum_spanning,
    top_sort,
    topological_sort,
)
from algorithms.graph.transitive_closure_dfs import Graph as ClosureGraph
from algorithms.heap import ListNode as HeapListNode
from algorithms.heap import get_skyline, k_closest, merge_k_lists
from algorithms.heap import max_sliding_window as heap_window
from algorithms.linked_list import (
    copy_random_pointer_v2,
    first_cyclic_node,
    is_sorted,
    merge_two_list,
    reverse_list,
)
from algorithms.linked_list.copy_random_pointer import (
    RandomListNode as OldRandomListNode,
)
from algorithms.linked_list.intersection import Node as IntersectionNode
from algorithms.linked_list.merge_two_list import Node as MergeNode
from algorithms.linked_list.partition import Node as PartitionNode
from algorithms.linked_list.partition import partition
from algorithms.matrix.matrix_inversion import invert_matrix
from algorithms.queue import (
    MovingAverage,
    ZigZagIterator,
    max_sliding_window,
    reconstruct_queue,
)
from algorithms.sorting import can_attend_meetings, max_heap_sort, min_heap_sort
from algorithms.stack import (
    first_is_consecutive,
    first_stutter,
    first_switch_pairs,
    is_valid,
    remove_min,
    second_stutter,
    second_switch_pairs,
    simplify_path,
)
from algorithms.stack.ordered_stack import OrderedStack as OldOrderedStack
from algorithms.string import knuth_morris_pratt
from algorithms.tree import TreeNode as TreeExport
from algorithms.tree import inorder, lca, min_depth, preorder, reverse, tree_print
from algorithms.tree.bst_depth_sum import depth_sum
from algorithms.tree.bst_kth_smallest import Node as RankNode
from algorithms.tree.traversal_inorder import Node as InorderNode
from algorithms.tree.traversal_inorder import TreeNode as TraversalTreeNode
from algorithms.tree.traversal_postorder import Node as PostorderNode
from algorithms.tree.traversal_preorder import Node as PreorderNode
from algorithms.tree.tree import TreeNode as OldTreeExport

if TYPE_CHECKING:
    from typing_extensions import assert_type


def test_shared_type_exports() -> None:
    assert Graph is data_structures.Graph is AdjacencyGraph is common.Graph is OldGraph
    assert ListNode is data_structures.ListNode is LinkedListNode
    assert ListNode is common.ListNode is OldListNode
    assert TreeNode is data_structures.TreeNode is BinaryTreeNode
    assert TreeNode is common.TreeNode is OldTreeNode
    assert TreeNode is TreeExport is OldTreeExport is TraversalTreeNode


def test_graph_consumers() -> None:
    graph = Graph.unweighted({"s": ["t"]})
    assert bfs_traverse(graph, "s") == {"s", "t"}
    assert dfs_traverse(graph, "s") == {"s", "t"}
    assert dfs_traverse_recursive(graph, "s") == {"s", "t"}
    assert dijkstra(graph, "s", "t") == (1, ["s", "t"])
    assert bellman_ford(graph, "s")
    assert dijkstra(graph, "s", None) == dijkstra(graph, "s")
    labelled: Graph[str | None] = Graph({"s": {None: 1}, None: {"t": 1}})
    distance, path = dijkstra(labelled, "s", None)
    assert distance == 1 and path == ["s", None]
    if TYPE_CHECKING:
        assert_type(path, list[str | None])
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


def test_linked_list_representations() -> None:
    assert OldRandomListNode is RandomListNode
    ring: DoublyLinkedListNode[int] | None = from_values(
        [1, 2, 3], DoublyLinkedListNode, circular=True
    )
    assert ring is not None and ring.prev is not None and ring.prev.val == 3
    assert first_cyclic_node(ring) is ring
    copied = to_singly_linked(ring)
    assert to_values(copied) == [1, 2, 3]
    flipped = reverse_list(ring)
    assert to_values(flipped) == [3, 2, 1]
    assert first_cyclic_node(flipped) is flipped
    assert to_values(to_doubly_linked(copied)) == [1, 2, 3]
    random = RandomListNode(label=1)
    random.random = random
    view: LinkedListNodeLike[int] = random
    clone = copy_random_pointer_v2(view)
    assert clone is not None and clone.random is clone and clone is not random
    node = HeapListNode(2)
    merged = merge_k_lists([ListNode(1), node, DoublyLinkedListNode(3)])
    assert merged is not None and merged.next is node
    assert to_values(merged) == [1, 2, 3]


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


def test_tree_representations() -> None:
    bst = BST()
    avl = AvlTree()
    red_black = RBTree()
    for key in (2, 1, 3):
        bst.insert(key)
        avl.insert(key)
        red_black.insert(RBNode(key, 1))
    array = ArrayTree.from_tree(avl)
    edges = AdjacencyTree.from_tree(array)
    containers: list[BinaryTreeLike] = [bst, avl, red_black, array, edges]
    views: list[TreeInput] = [*containers, bst.root, avl.root, red_black.root]
    for tree in views:
        node: BinaryNode | None = tree_root(tree)
        assert node is not None and node.left is not None and node.right is not None
        assert lca(tree, node.left, node.right) is node
        assert min_depth(tree) == min_depth(None, tree) == 2
        assert inorder(tree) == [1, 2, 3]
        assert preorder(to_tree_node(tree)) == [2, 1, 3]
    linked = TreeNode(1)
    ancestor: TreeNode | None = lca(linked, linked, linked)
    assert ancestor is linked
    assert to_level_order(reverse(edges)) == [2, 3, 1]
    assert to_level_order(edges) == [2, 1, 3]


def test_stack_representations() -> None:
    assert OldOrderedStack is OrderedStack
    array: ArrayStack[int] = ArrayStack.from_stack([1, 2, 3])
    linked: LinkedListStack[int] = LinkedListStack.from_stack(array)
    ordered = OrderedStack(stack_factory=LinkedListStack)
    for key in (2, 3, 1):
        ordered.push(key)
    views: list[StackLike[int]] = [array, linked, ordered]
    for view in views:
        assert first_is_consecutive(view)
        assert stack_values(view) == [1, 2, 3]
    pairs: ArrayStack[int] = second_switch_pairs(ordered)
    assert stack_values(pairs) == [2, 1, 3]
    assert stack_values(ordered) == [1, 2, 3]
    doubled: LinkedListStack[int] = first_stutter(linked)
    assert remove_min(doubled) is linked
    assert stack_values(linked) == [2, 2, 3, 3]
    assert first_stutter(deque(["x"])) == deque(["x", "x"])
    assert is_valid("[()]", stack_factory=ArrayStack)
    assert simplify_path("/a/../b", stack_factory=LinkedListStack) == "/b"


def test_queue_representations() -> None:
    array: ArrayQueue[int] = ArrayQueue.from_queue([2, 1, 3])
    linked: LinkedListQueue[int] = LinkedListQueue.from_queue(array)
    views: list[QueueLike[int]] = [array, linked]
    ends: DequeLike[int] = linked
    assert ends.peek_back() == 3
    for view in views:
        assert queue_values(view) == [2, 1, 3]
        assert max_sliding_window(view, 2, queue_factory=ArrayQueue) == [2, 3]
        moving = MovingAverage(2, queue_factory=LinkedListQueue)
        assert moving.extend(view) == [2, 1.5, 2]
    assert list(ZigZagIterator(array, linked, queue_factory=ArrayQueue)) == [
        2,
        2,
        1,
        1,
        3,
        3,
    ]
    people = LinkedListQueue.from_queue([(1, 1), (2, 0)])
    assert reconstruct_queue(people) == [[2, 0], [1, 1]]
    for queue in (
        PriorityQueue(["b", "a"], [2, 1]),
        HeapPriorityQueue(["b", "a"], [2, 1]),
    ):
        assert queue_values(queue) == ["a", "b"]
        assert queue.pop() == "a"


def test_heap_representations() -> None:
    array = BinaryHeap([4, 1, 1, 3])
    linked: LinkedHeap[int] = LinkedHeap(array)
    assert to_level_order(linked) == list(linked)
    views: list[HeapLike[int]] = [
        array,
        linked,
        HeapPriorityQueue(array),
        PriorityQueue(array),
    ]
    for view in views:
        assert view.remove_min() == 1
        view.insert(0)
        assert view.peek() == 0
    storage: HeapFactory[int] = LinkedHeap
    assert min_heap_sort(linked, heap_factory=storage) == [0, 1, 3, 4]
    assert max_heap_sort(array, heap_factory=HeapPriorityQueue) == [0, 1, 3, 4]
    assert heap_window([1, 7, 2], 2, heap_factory=BinaryHeap) == [7, 7]
    assert get_skyline([(1, 3, 4)], heap_factory=PriorityQueue) == [[1, 4], [3, 0]]
    assert k_closest([(1, 0), (4, 1)], 1, heap_factory=LinkedHeap) == [(1, 0)]
    merged = merge_k_lists([ListNode(1), ListNode(2)], heap_factory=BinaryHeap)
    assert to_values(merged) == [1, 2]
    queue = HeapPriorityQueue(["a", "b"], [2, 1], heap_factory=LinkedHeap)
    assert queue.pop() == "b"
    graph = Graph.unweighted({"a": ["b"]})
    assert dijkstra(graph, "a", "b", heap_factory=LinkedHeap) == (1, ["a", "b"])


def test_range_and_search_tree_types() -> None:
    bit = Fenwick_Tree([0.5, 1.5])
    sums: list[float] = bit.construct()
    bit.update_bit(sums, 0, 0.25)
    assert bit.get_sum(sums, 1) == 2.25
    tree = SegmentTree(["a", "b", "c"], lambda a, b: a + b)
    recursive = SegmentTreeRecursive(["a", "b", "c"], lambda a, b: a + b)
    result: str | None = tree.query(0, 2)
    assert result == recursive.query(0, 2) == "abc"
    tree.update(1, "d")
    assert tree.query(0, 2) == "adc"
    btree = BTree()
    btree.insert_key(4)
    keys: list[int] = btree.traverse_tree()
    assert keys == [4]
    tree_rb = RBTree()
    leaf = RBNode(7, 1)
    tree_rb.insert(leaf)
    assert tree_rb.minimum(leaf) is tree_rb.maximum(leaf) is leaf
    entries: list[dict[str, int]] = tree_rb.inorder()
    assert entries == [{"val": 7, "color": 0}]
    tree_rb.delete(leaf)
    assert tree_rb.root is None
    assert tree_print({1: ["a", 2]}) == ["1 -> a -> 2"]


def test_sequence_and_callback_types() -> None:
    trie = Trie()
    trie.insert("#a")
    assert trie.search("#a") and trie.starts_with("#")
    assert find_words([["#"], ["a", "b"]], ["#a", "ab#"]) == ["#a"]
    intervals = [Interval(2, 5), Interval(5, 7)]
    assert list(intervals[0]) == [2, 3, 4]
    assert Interval.print_intervals(intervals) == "Interval (2, 5)Interval (5, 7)"
    assert can_attend_meetings(intervals)
    assert not can_attend_meetings([(2, 5), (4, 7)])
    assert merge_intervals(None) is None
    words: list[str] = permute("ab")
    pairs: list[list[int]] = list(permute_iter([1, 2]))
    assert words == ["ab", "ba"] and pairs == [[1, 2], [2, 1]]
    assert n_sum(2, [1, 3], 4, compare_pair=lambda a, b, t: a + b - t) == [[1, 3]]
    assert knuth_morris_pratt([1, 2, 1], (1,)) == [0, 2]
    assert invert_matrix(((1, 0), (0, 1))) == [[1, 0], [0, 1]]


def test_array_item_types() -> None:
    values: list[str] = ["first"]
    result = flatten([["abc"], ("def",)], values)
    assert result is values and result == ["first", "abc", "def"]
    leaves: list[int] = list(flatten_iter([1, [2, [3]]]))
    assert leaves == [1, 2, 3]
    order = list(josephus(["a", "b", "c"], 2))
    modes = top_1([("a", 1), ("b", 2), ("a", 1)])
    assert order == ["b", "a", "c"] and modes == [("a", 1)]
    moved: list[int] = move_zeros([0, 1, 2])
    assert moved == [1, 2, 0]
    letters = n_sum(2, ["a", "b"], "ab")
    assert letters == [["a", "b"]]
    pairs = n_sum(2, [[1], [2]], 3, compare_pair=lambda a, b, t: a[0] + b[0] - t)
    assert pairs == [[[1], [2]]]
    compared = n_sum(
        2,
        [[1], [2]],
        [3],
        compare_pair=lambda a, b, target: a[0] + b[0] - target[0],
    )
    assert compared == pairs
    if TYPE_CHECKING:
        assert_type(result, list[str])
        assert_type(order, list[str])
        assert_type(modes, list[tuple[str, int]])
        assert_type(pairs, list[list[list[int]]])
        assert_type(letters, list[list[str]])
        assert_type(compared, list[list[list[int]]])
        assert_type(
            n_sum(3, [1, 2, 3], 6, compare_pair=lambda a, b, t: a + b - t),
            list[list[int]],
        )


def test_n_sum_target_types() -> None:
    decimals = n_sum(3, [Decimal(1), Decimal(2), Decimal(3)], Decimal(6))
    floats = n_sum(3, [1.0, 2.0, 3.0], 6.0)
    # A custom two-sum comparison can handle a different target type.
    pairs = n_sum(
        2,
        [Decimal(1), Decimal(2)],
        3.0,
        compare_pair=lambda a, b, t: (a + b > t) - (a + b < t),
    )
    assert decimals == [[Decimal(1), Decimal(2), Decimal(3)]]
    assert floats == [[1.0, 2.0, 3.0]]
    assert pairs == [[Decimal(1), Decimal(2)]]
    if TYPE_CHECKING:
        assert_type(decimals, list[list[Decimal]])
        assert_type(floats, list[list[float]])
        assert_type(pairs, list[list[Decimal]])


def test_labelled_graph_results() -> None:
    rows = {"s": ["t"]}
    graph = Graph.unweighted(rows)
    clone = clone_graph(graph)
    assert clone is not graph and clone["s"] == graph["s"]
    paths = find_all_path(graph, "s", "t")
    shortest = find_shortest_path(rows, "s", "t")
    assert paths == [shortest] == [["s", "t"]]
    matching = max_matching(graph)
    assert matching == [("s", "t")]
    assert max_matching(2, [(0, 1)]) == [(0, 1)]
    order = topological_sort(graph)
    assert order == KahnsSolution().topological_sort(rows) == ["s", "t"]
    assert top_sort(graph) == ["t", "s"] and not contains_cycle(graph)
    assert topological_sort(2, [(0, 1)]) == [0, 1]
    named = Tarjan(rows).sccs
    labels = Tarjan(graph).sccs
    assert named[0][0].name == "t" and labels == [["t"], ["s"]]
    if TYPE_CHECKING:
        assert_type(clone, Graph[str])
        assert_type(paths, list[list[str]])
        assert_type(shortest, list[str] | None)
        assert_type(matching, list[tuple[str, str]])
        assert_type(order, list[str])
        assert_type(max_matching(2, [(0, 1)]), list[tuple[int, int]])
        assert_type(topological_sort(2, [(0, 1)]), list[int])
        assert_type(named, list[list[Node]])
        assert_type(labels, list[list[str]])
        assert_type(Dijkstra(2).vertices, list[int])
        assert_type(Dijkstra(graph).vertices, list[str])
        assert_type(ClosureGraph(2).graph, dict[int, list[int]])
        assert_type(ClosureGraph(graph).graph, dict[str, list[str]])


def test_weighted_graph_types() -> None:
    edges = EdgeList([("s", "t", 2)])
    costs = {"s": [("t", 2)]}
    path, cost = a_star(costs, "s", "t", lambda label: len(label) - 1)
    assert (path, cost) == a_star(edges, "s", "t", lambda _: 0) == (["s", "t"], 2)
    assert prims_minimum_spanning({"s": [[2, "t"]]}) == 2
    assert dinic(edges, "s", "t") == maximum_flow_bfs(edges, "s", "t") == 2
    assert dinic([[0, 2], [0, 0]], 0, 1) == 2
    chain: Graph[str | None] = Graph({"s": {None: 1}, None: {"s": 1}})
    states = iterating_markov_chain(chain, "s")
    assert [next(states), next(states)] == [None, "s"]
    empty: Graph[str] = Graph({"s": {}})
    assert next_state(empty, "s") is None
    missing = iterating_markov_chain(empty, "s")
    assert next(missing) is next(missing) is None
    if TYPE_CHECKING:
        assert_type(path, list[str] | None)
        assert_type(next_state(empty, "s"), str | None)


def test_collection_payload_types() -> None:
    items = [{"key": 1}, {"key": 2}]
    for queue in (PriorityQueue(items, [1, 1]), HeapPriorityQueue(items, [1, 1])):
        first = queue.pop()
        assert first is items[0] and queue.peek() is items[1]
        queue.push(first, 0)
        assert queue.pop() is first
        if TYPE_CHECKING:
            assert_type(first, dict[str, int])
    linked = LinkedListStack.from_stack(["a", "b"])
    swapped = first_switch_pairs(linked)
    assert swapped is linked and stack_values(swapped) == ["b", "a"]
    doubled = second_stutter(deque(["a"]))
    assert doubled == deque(["a", "a"])
    if TYPE_CHECKING:
        assert_type(PriorityQueue(["b", "a"]).pop(), str)
        assert_type(HeapPriorityQueue([2, 1]).peek(), int)
        assert_type(swapped, LinkedListStack[str])
        assert_type(doubled, deque[str])
        assert_type(first_stutter(OrderedStack()), OrderedStack)
        assert_type(second_stutter(OrderedStack()), OrderedStack)
        assert_type(first_switch_pairs(OrderedStack()), ArrayStack[int])
        assert_type(second_switch_pairs(OrderedStack()), ArrayStack[int])
        assert_type(first_stutter(ArrayStack[str]()), ArrayStack[str])
        assert_type(second_switch_pairs(["a", "b"]), list[str])


if __name__ == "__main__":
    test_array_item_types()
    test_n_sum_target_types()
    test_labelled_graph_results()
    test_weighted_graph_types()
    test_collection_payload_types()
    test_shared_type_exports()
    test_graph_consumers()
    test_graph_representations()
    test_list_consumers()
    test_linked_list_representations()
    test_legacy_constructors()
    test_tree_consumers()
    test_tree_representations()
    test_stack_representations()
    test_queue_representations()
    test_heap_representations()
    test_range_and_search_tree_types()
    test_sequence_and_callback_types()
