"""
We are asked to design an efficient data structure
that allows us to add and search for words.
The search can be a literal word or regular expression
containing “.”, where “.” can be any letter.

Example:
addWord(“bad”)
addWord(“dad”)
addWord(“mad”)
search(“pad”) -> false
search(“bad”) -> true
search(“.ad”) -> true
search(“b..”) -> true

For a word of length k, insertion and exact lookup in the trie cost O(k). A
wildcard query can visit every node in its matching prefixes. Slicing the
remaining pattern costs up to O(k) per visited node. The length-indexed version
can compare all m words of length k in O(mk) time.

>>> words = WordDictionary()
>>> words.add_word("cat")
>>> words.search("c.t"), words.search("c.")
(True, False)
"""

from __future__ import annotations

import collections


class TrieNode:
    def __init__(self, letter: str, is_terminal: bool = False) -> None:
        self.children: dict[str, TrieNode] = {}
        self.letter = letter
        self.is_terminal = is_terminal


class WordDictionary:
    def __init__(self) -> None:
        self.root = TrieNode("")

    def add_word(self, word: str) -> None:
        cur = self.root
        for letter in word:
            if letter not in cur.children:
                cur.children[letter] = TrieNode(letter)
            cur = cur.children[letter]
        cur.is_terminal = True

    def search(self, word: str, node: TrieNode | None = None) -> bool:
        cur = node
        if not cur:
            cur = self.root
        for i, letter in enumerate(word):
            # if dot
            if letter == ".":
                if i == len(word) - 1:  # if last character
                    return any(child.is_terminal for child in cur.children.values())
                return any(
                    self.search(word[i + 1 :], child) for child in cur.children.values()
                )
            # if letter
            if letter not in cur.children:
                return False
            cur = cur.children[letter]
        return cur.is_terminal


class WordDictionary2:
    def __init__(self) -> None:
        self.word_dict: dict[int, list[str]] = collections.defaultdict(list)

    def add_word(self, word: str) -> None:
        self.word_dict[len(word)].append(word)

    def search(self, word: str) -> bool:
        if "." not in word:
            return word in self.word_dict[len(word)]
        for v in self.word_dict[len(word)]:
            # match xx.xx.x with yyyyyyy
            for i, ch in enumerate(word):
                if ch != v[i] and ch != ".":
                    break
            else:
                return True
        return False
