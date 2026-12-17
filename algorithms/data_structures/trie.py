"""
String trie with exact word and prefix queries.

Each operation takes O(k) time for k characters. Inserting a new word
allocates up to k nodes. The empty string is a prefix even in an empty trie.

>>> trie = Trie()
>>> trie.insert("pear")
>>> trie.search("pea"), trie.starts_with("pea")
(False, True)
"""

import collections


class TrieNode:
    def __init__(self) -> None:
        self.children: collections.defaultdict[str, TrieNode] = collections.defaultdict(
            TrieNode
        )
        self.is_word = False


class Trie:
    def __init__(self) -> None:
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        current = self.root
        for letter in word:
            current = current.children[letter]
        current.is_word = True

    def search(self, word: str) -> bool:
        current = self.root
        for letter in word:
            child = current.children.get(letter)
            if child is None:
                return False
            current = child
        return current.is_word

    def starts_with(self, prefix: str) -> bool:
        current = self.root
        for letter in prefix:
            child = current.children.get(letter)
            if child is None:
                return False
            current = child
        return True
