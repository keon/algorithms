"""
Word Search II

Given a board of characters and a list of words, find all words that can
be constructed from adjacent cells (horizontally or vertically). Each cell
may only be used once per word. Uses a trie for efficient prefix matching.

Reference: https://leetcode.com/problems/word-search-ii/

Complexity:
    Time:  O(M * N * 4^L) where M*N is board size, L is max word length
    Space: O(W * L + M * N) for W words and the visited grid
"""

from __future__ import annotations

from algorithms.data_structures.trie import Trie, TrieNode


def find_words(board: list[list[str]], words: list[str]) -> list[str]:
    """Find all words from the list that exist on the board.

    Builds a trie from the word list, then uses backtracking to search
    the board for each word.

    Args:
        board: A 2D grid of characters.
        words: A list of words to search for.

    Returns:
        A list of words found on the board.

    Examples:
        >>> board = [['o','a','a','n'], ['e','t','a','e']]
        >>> sorted(find_words(board, ['eat', 'oath']))
        ['eat']
    """
    trie = Trie()
    for word in words:
        trie.insert(word)

    found: set[str] = set()
    used = [[False] * len(row) for row in board]
    for row in range(len(board)):
        for col in range(len(board[row])):
            _backtrack(board, row, col, trie.root, "", used, found)
    return list(found)


def _backtrack(
    board: list[list[str]],
    row: int,
    col: int,
    trie: TrieNode,
    prefix: str,
    used: list[list[bool]],
    found: set[str],
) -> None:
    """Recursively search the board for words matching the trie."""
    if trie.is_word:
        found.add(prefix)
    if not (0 <= row < len(board) and 0 <= col < len(board[row])) or used[row][col]:
        return
    char = board[row][col]
    child = trie.children.get(char)
    if child is None:
        return
    used[row][col] = True
    for dr, dc in ((1, 0), (0, 1), (-1, 0), (0, -1)):
        _backtrack(board, row + dr, col + dc, child, prefix + char, used, found)
    used[row][col] = False
