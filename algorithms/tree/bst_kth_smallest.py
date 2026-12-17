"""Return the value at one-based rank k in a search tree.
Out-of-range ranks raise IndexError.

The iterative search takes O(h + k) time and O(h) space for height h. The
recursive solution collects all n values in O(n) time and space.

>>> from algorithms.data_structures import ArrayTree
>>> tree = ArrayTree([2, 1, 3])
>>> kth_smallest(tree, 2)
2
"""

from algorithms.data_structures.tree import BinaryNode, TreeInput, tree_root
from algorithms.data_structures.tree import Node as Node
from algorithms.data_structures.tree import TreeNode as TreeNode


def kth_smallest(root: TreeInput, k: int) -> int:
    root = tree_root(root)
    if k < 1:
        raise IndexError("Rank outside tree")
    stack: list[BinaryNode] = []
    while root is not None or stack:
        while root is not None:
            stack.append(root)
            root = root.left
        root = stack.pop()
        k -= 1
        if k == 0:
            return root.val
        root = root.right
    raise IndexError("Rank outside tree")


class Solution:
    def kth_smallest(self, root: TreeInput, k: int) -> int:
        if k < 1:
            raise IndexError("Rank outside tree")
        count: list[int] = []
        self.helper(root, count)
        return count[k - 1]

    def helper(self, node: TreeInput, count: list[int]) -> None:
        node = tree_root(node)
        if node is None:
            return

        self.helper(node.left, count)
        count.append(node.val)
        self.helper(node.right, count)


if __name__ == "__main__":
    n1 = Node(100)
    n2 = Node(50)
    n3 = Node(150)
    n4 = Node(25)
    n5 = Node(75)
    n6 = Node(125)
    n7 = Node(175)
    n1.left, n1.right = n2, n3
    n2.left, n2.right = n4, n5
    n3.left, n3.right = n6, n7
    print(kth_smallest(n1, 2))
    print(Solution().kth_smallest(n1, 2))
