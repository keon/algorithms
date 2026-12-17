# Tree inputs

Use `algorithms.data_structures` for storage and `algorithms.tree` for operations.
A binary algorithm accepts a node, a container with a `root`, or `None`.
A child can itself serve as a subtree root.

| Input | How to get a node | Shape |
|---|---|---|
| `TreeNode` and legacy `Node` | `root.left`, `root.right` | Mutable links. `data` and `val` refer to the same value. |
| `ArrayTree(values)` | `tree.node(index)` | Compact level order. Each present node consumes two child slots. |
| `ArrayTree(values, heap_indexed=True)` | `tree.node(index)` | Children of index `i` occupy `2*i+1` and `2*i+2`. |
| `AdjacencyTree(root_id, nodes)` | `tree.node(id)` | Integer IDs map to `(value, left_id, right_id)`. IDs are independent of values. |
| `BST`, `AvlTree`, `RBTree` | `tree.root` | Live nodes. Insertions and deletions can change the root. |
| Custom node or container | `tree_root(tree)` | Implement `BinaryNode` or `BinaryTreeLike` with stable node identities. |

`BinaryNode` exposes an integer `val` and two child references, `left` and
`right`. Missing children use `None`. Zero, negative numbers and repeated
values are ordinary data. `BinaryTreeLike.root` yields such a node or `None`.
Callers supplying custom links must provide an acyclic tree with one parent
per non-root node.

For AVL trees, `tree.root` and `tree.node` refer to the same node. Its
`left` and `right` properties now return child nodes or `None`. Code that
traversed the internal AVL subtree wrappers can reach those wrappers through
`left_tree` and `right_tree`.

## Converting without changing the source

```python
from algorithms.data_structures import (
    AdjacencyTree, ArrayTree, to_level_order, to_tree_node,
)
from algorithms.tree import is_same_tree, lca

compact = ArrayTree([4, None, 7, 4])
heap = ArrayTree([4, None, 7, None, None, 4], heap_indexed=True)
edges = AdjacencyTree(10, {
    10: (4, None, 20),
    20: (7, 30, None),
    30: (4, None, None),
})
assert is_same_tree(compact, heap) and is_same_tree(heap, edges)
assert lca(edges, edges.node(20), edges.node(30)) is edges.node(20)
assert to_level_order(to_tree_node(edges)) == [4, None, 7, 4]
```

`ArrayTree.from_tree(tree)` makes a compact array. `AdjacencyTree.from_tree(tree)`
assigns new IDs starting at zero in breadth-first order. `to_level_order`
omits trailing gaps. `to_tree_node` returns independent mutable links. Each
conversion preserves values and child positions in O(n) time and space.
These copies omit parent links, colors, balance factors and original IDs.
Read-only operations access the original nodes directly.

Both indexed constructors reject orphans. Adjacency input also rejects
unknown IDs, cycles, shared children and unreachable nodes. Use
`ArrayTree()` or `AdjacencyTree(None, {})` for an empty indexed tree.

## Algorithm contracts

| Operations | Behavior across representations |
|---|---|
| `inorder`, `preorder`, `postorder` and their `_rec` variants | Return values in traversal order. Iterative versions avoid Python's recursion limit. |
| `level_order`, `zigzag_level` | Return a list for each level. Zigzag reverses alternating levels. |
| `left_view`, `right_view`, `top_view`, `bottom_view` | Use breadth-first order, visiting the left child first. The bottom view keeps the last node at a horizontal position. |
| `height`, `max_height`, `min_height`, `min_depth` | Count nodes on a path. An empty tree has height zero. `min_depth(None, tree)` remains supported. |
| `count_left_node`, `num_empty`, `depth_sum` | Count left children, missing child slots and the sum of values weighted by depth respectively. Root depth is one for `depth_sum`. |
| `is_balanced`, `is_symmetric`, `is_symmetric_iterative` | Check subtree heights or mirror symmetry. |
| `is_same_tree`, `is_subtree` | Compare values and shape, even across storage formats. Every tree contains the empty subtree. |
| `find_deepest_left`, `lca` | Return original nodes through `DeepestLeft.Node` or directly. General LCA compares identity and requires both targets to be present. |
| `binary_tree_paths`, `has_path_sum`, `path_sum` and numbered variants | Use root-to-leaf paths. DFS and BFS can enumerate matching paths in different orders. |
| `longest_consecutive`, `max_path_sum` | Follow increasing parent-to-child runs or find the best path through any node. The empty maximum sum is negative infinity. |
| `tree_print` | Return branch strings in level order. The original dictionary format still works. |
| `serialize`, `deserialize` | Preorder with `#` for missing children. Decoding produces linked nodes and rejects incomplete or extra subtrees. |

### Search trees

`is_bst` and `validate_bst` use strict order. Equal keys fail validation,
including in an `RBTree` that stores duplicates. `validate_bst` also returns
the actual minimum and maximum. For ordered queries, supply a valid BST.

| Operations | Contract |
|---|---|
| `BSTIterator`, `kth_smallest` and `Solution.kth_smallest` | Inorder iteration and one-based rank. Invalid ranks raise `IndexError`. |
| `closest_value` | Return the nearest key. An empty input raises `ValueError`. |
| `predecessor`, `successor` | Return the original node with the nearest strictly smaller or larger key, or `None`. |
| `lowest_common_ancestor` in `bst_lowest_common_ancestor` | Search by key. Both keys must occur in the tree. |
| `array_to_bst` | Build a balanced linked tree from sorted keys. |
| `construct_tree_util`, `construct_tree` | Reconstruct a full binary tree from distinct preorder and postorder keys. The utility returns the root and the wrapper returns inorder values. |
| `num_trees` | Count BST shapes for a nonnegative number of keys. |

### Mutation and ownership

| Operation | Bare `TreeNode`, including `bst.root` | `BST`, `AvlTree` or `RBTree` container | Indexed tree or other read-only node |
|---|---|---|---|
| `reverse` | Swap links in place and return `None` | Return a mirrored linked copy | Return a mirrored linked copy |
| `bin_tree_to_list` | Reuse nodes as previous and next links | Return a separate inorder list | Return a separate inorder list |
| `Solution.delete_node` in `bst_delete_node` | Edit the tree and return the replacement root | Update the container and return its current root | Return the root of a modified linked copy |

Pass the **container** to preserve its search and balance invariants. Passing
`bst.root` hands over mutable links. AVL and red-black nodes alone lack the
owning container needed to rebalance, so those inputs produce copies.

### Specialized trees

`WordDictionary` and `WordDictionary2` accept strings and support `.` as a
single-character wildcard, including queries after adding the empty string.
B-trees and tries can have more than two children. KD-trees store points.
Fenwick, segment and van Emde Boas trees have their own indexing rules.
Use their native operations. To inspect an integer binary heap as a tree,
skip its sentinel with `ArrayTree(heap.heap[1:])`.
