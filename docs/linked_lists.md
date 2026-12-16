# Linked list inputs

Pass a head node or `None` to the functions in `algorithms.linked_list`.
The heap-based `merge_k_lists` in `algorithms.heap` takes a sequence of heads.
The [shared node definitions](../algorithms/data_structures/linked_list.py)
live in `algorithms.data_structures`.

| Representation | Payload | Links |
|---|---|---|
| `ListNode(val, next)` | `val` or `value` | `next`, ending at `None` by default |
| `SinglyLinkedListNode(value)` | `value` or `val` | `next` |
| `DoublyLinkedListNode(value)` | `value` or `val` | `next` and `prev` |
| `RandomListNode(label)` | `label`, `val` or `value` | `next` and an independent `random` reference |
| Circular list | Same as its node type | Tail links to head. A doubly linked head also links back to the tail. |

The older `Node(x=...)`, optional-value and heap constructors remain available.
`LinkedListNodeLike` describes read access to `val` and `next`. Custom nodes
need writable links for reordering, and a writable payload for `partition`
and `delete_node`. The algorithms use identity for links, so repeated values,
unhashable nodes and nodes that evaluate to false are safe.

## Building and converting

```python
from algorithms.data_structures import (
    DoublyLinkedListNode, from_values, to_singly_linked, to_values,
)
from algorithms.linked_list import first_cyclic_node, reverse_list

head = from_values([2, 0, 2], DoublyLinkedListNode, circular=True)
assert head.prev is head.next.next
copy = to_singly_linked(head)
assert copy is not head and first_cyclic_node(copy) is copy
old_tail = head.prev
head = reverse_list(head)
assert head is old_tail and head.next.prev is head
assert to_values(head) == [2, 0, 2]
```

`iter_nodes` visits nodes in order. `to_values` collects payloads.
`to_singly_linked` and `to_doubly_linked` allocate new nodes and preserve
the ring shape. They reuse payload objects and omit random links. Use a
random-pointer copy function to clone those links as well.

For a queue or stack, use `from_values(container)` to copy its iteration
order into an independent list. Rewiring a container's private links would
bypass its size and endpoint bookkeeping. Standalone `QueueNode` and
`StackNode` objects expose the same `val` alias.

## Where a traversal ends

A ring is read once, starting at the supplied head. Sorted order, rank,
indices and digits all use this order. A cycle that enters an interior node
has no such boundary. Whole-list operations raise `ValueError` on that shape.
Cycle detection, intersection and random-pointer copying accept arbitrary
cycles. The local `delete_node` operation only inspects the given node and
its successor.

## Operations

| Functions | Contract |
|---|---|
| `is_cyclic`, `first_cyclic_node` | Follow `next` only. Return a boolean or the actual entry node. |
| `intersection` | Find the first shared node encountered from the first head. This also defines the result when two heads enter the same ring at different points. |
| `is_sorted` | Check nondecreasing order within a single traversal. |
| `is_palindrome`, `is_palindrome_stack`, `is_palindrome_dict` | Compare mirrored payloads. The first version temporarily reverses half the list and restores the original links even if comparison raises. |
| `kth_to_last`, `kth_to_last_dict`, `kth_to_last_eval` | Count from one and return the actual node. Empty input or a nonpositive rank yields `False`. For a rank beyond a nonempty list, the two-pointer version raises `IndexError` and the other two return `False`. |
| `convert_to_list`, `convert_to_str`, `add_two_numbers` | Encode nonnegative integers as least-significant digit first. Addition reads one lap per input, treats empty inputs as zero and returns a fresh linear chain. |
| `copy_random_pointer_v1`, `copy_random_pointer_v2` | Clone all nodes reachable by `next` or `random`, including shared targets, cycles and targets outside the main chain. Plain nodes contribute no random link. |

### In-place edits

Keep the returned head when an operation can change it. Reordering updates
`prev` on each doubly linked node, preserves the original node objects and
leaves `random` references attached to their original targets. A mixed list
can only be traversed backward through nodes that have `prev`.

| Functions | Effect |
|---|---|
| `reverse_list`, `reverse_list_recursive` | Reverse the traversal. Use the iterative version for long lists. |
| `rotate_right`, `swap_pairs` | Rotate by a number of positions or exchange adjacent nodes. Rotating a ring changes just the head. |
| `merge_two_list`, `merge_two_list_recur`, `merge_k_lists` | Splice sorted inputs. Each shared node appears once, after its predecessors. If any input is circular the result is circular. Use the iterative versions for long inputs. |
| `partition` | Move values below the pivot to the front by swapping payloads. The head and all links stay in place. |
| `delete_node` | Copy the successor's payload and detach the successor. Requires a distinct successor. For a ring, use `remove_range` if the removed successor could be your external head. |
| `remove_dups`, `remove_dups_without_set` | Retain the first node for each value. The set version requires hashable values. The runner version also accepts unhashable values. The original `remove_dups_wothout_set` spelling remains available. |
| `remove_range` | Remove an inclusive zero-based range. Negative or reversed bounds raise `ValueError`. A range extending beyond the tail stops there. |
