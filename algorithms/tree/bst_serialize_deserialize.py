"""Preorder encoding with an explicit # for each missing child.

Both operations use O(n) time and space for n bounded-size values.

>>> from algorithms.data_structures import ArrayTree
>>> tree = ArrayTree([2, 1, 3])
>>> serialize(deserialize(serialize(tree)))
'2 1 # # 3 # #'
"""

from algorithms.data_structures.tree import TreeInput, TreeNode, tree_root


def serialize(root: TreeInput) -> str:
    values: list[str] = []
    pending = [tree_root(root)]
    while pending:
        node = pending.pop()
        if node is None:
            values.append("#")
        else:
            values.append(str(node.val))
            pending.extend((node.right, node.left))
    return " ".join(values)


def deserialize(data: str) -> TreeNode | None:
    """Rebuild a linked tree, rejecting truncated and extra subtrees."""
    # In reverse preorder both children are ready before their parent.
    children: list[TreeNode | None] = []
    for token in reversed(data.split()):
        if token == "#":
            children.append(None)
        elif len(children) < 2:
            raise ValueError("Missing child in serialized tree")
        else:
            children.append(TreeNode(int(token), children.pop(), children.pop()))
    if len(children) != 1:
        raise ValueError("Expected one serialized tree")
    return children[0]
