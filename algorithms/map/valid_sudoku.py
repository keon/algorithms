"""
Valid Sudoku

Determine if a partially filled 9x9 Sudoku board is valid. A board is
valid if each row, column, and 3x3 sub-box contains no duplicate digits.

Reference: https://leetcode.com/problems/valid-sudoku/

Complexity:
    Time:  O(1) (board is always 9x9)
    Space: O(1)
"""

from __future__ import annotations


def is_valid_sudoku(board: list[list[str]]) -> bool:
    """Check whether a Sudoku board configuration is valid.

    Args:
        board: 9x9 grid where empty cells are represented by '.'.

    Returns:
        True if the board is valid, False otherwise.

    Examples:
        >>> is_valid_sudoku([['.' for _ in range(9)] for _ in range(9)])
        True
    """
    if len(board) != 9 or any(len(row) != 9 for row in board):
        return False
    return valid_cells(board)


def valid_cells(board: list[list[str]]) -> bool:
    """Check the row, column and box rules even on a partial solver grid."""
    digits = set("123456789")
    seen = set()
    for i, row in enumerate(board):
        for j, cell in enumerate(row):
            if cell == ".":
                continue
            if cell not in digits:
                return False
            for group in (("row", i), ("col", j), ("box", i // 3 * 3 + j // 3)):
                if (group, cell) in seen:
                    return False
                seen.add((group, cell))
    return True
