"""Regression cases for the four BST metrics, sharing the original example."""

import pytest

from algorithms import TreeNode
from algorithms.data_structures import BST
from algorithms.tree.bst_count_left_node import count_left_node
from algorithms.tree.bst_depth_sum import depth_sum
from algorithms.tree.bst_height import height
from algorithms.tree.bst_num_empty import num_empty


@pytest.fixture
def root() -> TreeNode:
    tree = BST()
    for value in (9, 6, 12, 3, 8, 10, 15, 7, 18):
        tree.insert(value)
    assert tree.root is not None
    return tree.root


def test_count_left_node(root: TreeNode) -> None:
    assert count_left_node(root) == 4


def test_depth_sum(root: TreeNode) -> None:
    assert depth_sum(root, 4) == 253


def test_height(root: TreeNode) -> None:
    assert height(root) == 4


def test_num_empty(root: TreeNode) -> None:
    assert num_empty(root) == 10
