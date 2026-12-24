"""
Red-black tree of integer keys, including duplicates.

Insert and delete take O(log n) time. In-order traversal returns all n keys
and their colors in O(n) time. An empty tree has no root.

>>> tree = RBTree()
>>> tree.insert(RBNode(4, 1))
>>> tree.inorder()
[{'val': 4, 'color': 0}]
"""

from __future__ import annotations


class RBNode:
    def __init__(
        self,
        val: int,
        is_red: int,
        parent: RBNode | None = None,
        left: RBNode | None = None,
        right: RBNode | None = None,
    ) -> None:
        self.val = val
        self.parent = parent
        self.left = left
        self.right = right
        self.color = is_red


class RBTree:
    def __init__(self) -> None:
        self.root: RBNode | None = None

    def left_rotate(self, node: RBNode) -> None:
        # set the node as the left child node of the current node's right node
        right_node = node.right
        if right_node is None:
            return
        else:
            # right node's left node become the right node of current node
            node.right = right_node.left
            if right_node.left is not None:
                right_node.left.parent = node
            right_node.parent = node.parent
            # check the parent case
            if node.parent is None:
                self.root = right_node
            elif node is node.parent.left:
                node.parent.left = right_node
            else:
                node.parent.right = right_node
            right_node.left = node
            node.parent = right_node

    def right_rotate(self, node: RBNode) -> None:
        # set the node as the right child node of the current node's left node
        left_node = node.left
        if left_node is None:
            return
        else:
            # left node's right  node become the left node of current node
            node.left = left_node.right
            if left_node.right is not None:
                left_node.right.parent = node
            left_node.parent = node.parent
            # check the parent case
            if node.parent is None:
                self.root = left_node
            elif node is node.parent.left:
                node.parent.left = left_node
            else:
                node.parent.right = left_node
            left_node.right = node
            node.parent = left_node

    def insert(self, node: RBNode) -> None:
        # the inserted node's color is default is red
        root: RBNode | None = self.root
        insert_node_parent = None
        # find the position of inserted node
        while root is not None:
            insert_node_parent = root
            root = root.right if insert_node_parent.val <= node.val else root.left
        # set the n ode's parent node
        node.parent = insert_node_parent
        if insert_node_parent is None:
            # case 1  inserted tree is null
            self.root = node
        elif insert_node_parent.val > node.val:
            # case 2 not null and find left or right
            insert_node_parent.left = node
        else:
            insert_node_parent.right = node
        node.left = None
        node.right = None
        node.color = 1
        self.fix_insert(node)

    def fix_insert(self, node: RBNode) -> None:
        """Restore the red-parent rule, rotating around the grandparent."""
        if node.parent is None:
            self.root = node
        while node.parent is not None and node.parent.color == 1:
            parent = node.parent
            grandparent = parent.parent
            # The root was black before insertion.
            assert grandparent is not None
            on_left = parent is grandparent.left
            uncle = grandparent.right if on_left else grandparent.left
            if uncle is not None and uncle.color == 1:
                parent.color = uncle.color = 0
                grandparent.color = 1
                node = grandparent
                continue

            # Straighten an inner child before rotating the grandparent.
            if on_left and node is parent.right:
                self.left_rotate(parent)
                parent = node
            elif not on_left and node is parent.left:
                self.right_rotate(parent)
                parent = node
            parent.color = 0
            grandparent.color = 1
            if on_left:
                self.right_rotate(grandparent)
            else:
                self.left_rotate(grandparent)
            break
        assert self.root is not None
        self.root.color = 0

    def transplant(self, node_u: RBNode, node_v: RBNode | None) -> None:
        """
        replace u with v
        :param node_u: replaced node
        :param node_v:
        :return: None
        """
        if node_u.parent is None:
            self.root = node_v
        elif node_u is node_u.parent.left:
            node_u.parent.left = node_v
        elif node_u is node_u.parent.right:
            node_u.parent.right = node_v
        # check is node_v is None
        if node_v:
            node_v.parent = node_u.parent

    def maximum(self, node: RBNode) -> RBNode:
        """
        find the max node when node regard as a root node
        :param node:
        :return: max node
        """
        temp_node = node
        while temp_node.right is not None:
            temp_node = temp_node.right
        return temp_node

    def minimum(self, node: RBNode) -> RBNode:
        """
        find the minimum node when node regard as a root node
        :param node:
        :return: minimum node
        """
        temp_node = node
        while temp_node.left:
            temp_node = temp_node.left
        return temp_node

    def delete(self, node: RBNode) -> None:
        # A temporary black leaf retains the missing child's parent and side
        # through rotations. Remove it once the black heights agree again.
        leaf = None
        removed = self.minimum(node.right) if node.left and node.right else node
        if removed.color == 0 and not removed.left and not removed.right:
            leaf = RBNode(0, 0, parent=removed)
            removed.right = leaf
        node_color = node.color
        if node.left is None:
            temp_node = node.right
            self.transplant(node, node.right)
        elif node.right is None:
            temp_node = node.left
            self.transplant(node, node.left)
        else:
            # The successor takes the place and color of the deleted node.
            node_min = removed
            node_color = node_min.color
            temp_node = node_min.right
            if node_min.parent is not node:
                self.transplant(node_min, node_min.right)
                node_min.right = node.right
                node_min.right.parent = node_min
            self.transplant(node, node_min)
            node_min.left = node.left
            node_min.left.parent = node_min
            node_min.color = node.color
        if node_color == 0:
            # The temporary leaf covers removal of a childless black node.
            assert temp_node is not None
            self.delete_fixup(temp_node)
        if leaf is not None:
            self.transplant(leaf, None)

    def delete_fixup(self, node: RBNode) -> None:
        """Restore equal black heights after deleting a black node."""
        while node is not self.root and node.color == 0:
            parent = node.parent
            assert parent is not None
            on_left = node is parent.left
            sibling = parent.right if on_left else parent.left
            # The sibling subtree had the same black height before deletion.
            assert sibling is not None
            rotate = self.left_rotate if on_left else self.right_rotate
            if sibling.color == 1:
                sibling.color = 0
                parent.color = 1
                rotate(parent)
                sibling = parent.right if on_left else parent.left
                assert sibling is not None

            near = sibling.left if on_left else sibling.right
            far = sibling.right if on_left else sibling.left
            if far is None or far.color == 0:
                if near is None or near.color == 0:
                    # Both nephews are black. Propagate the deficit upward.
                    sibling.color = 1
                    node = parent
                    continue
                # Move the red nephew to the far side.
                sibling.color = 1
                near.color = 0
                if on_left:
                    self.right_rotate(sibling)
                else:
                    self.left_rotate(sibling)
                sibling, far = near, sibling

            sibling.color = parent.color
            parent.color = far.color = 0
            rotate(parent)
            return
        node.color = 0

    def inorder(self) -> list[dict[str, int]]:
        res: list[dict[str, int]] = []
        if not self.root:
            return res
        stack: list[RBNode] = []
        root: RBNode | None = self.root
        while root or stack:
            while root:
                stack.append(root)
                root = root.left
            root = stack.pop()
            res.append({"val": root.val, "color": root.color})
            root = root.right
        return res


if __name__ == "__main__":
    rb = RBTree()
    children = [11, 2, 14, 1, 7, 15, 5, 8, 4]
    for child in children:
        node = RBNode(child, 1)
        print(child)
        rb.insert(node)
    print(rb.inorder())
