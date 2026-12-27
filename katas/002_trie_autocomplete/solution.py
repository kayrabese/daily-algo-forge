from typing import List, Dict, Tuple

class TrieNode:
    def __init__(self) -> None:
        self.children: Dict[str, 'TrieNode'] = {}
        self.is_end_of_word: bool = False
        self.frequency: int = 0
        self.word: str | None = None

class TrieAutocomplete:
    def __init__(self) -> None:
        self.root = TrieNode()

    def insert(self, word: str, frequency: int = 1) -> None:
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end_of_word = True
        node.frequency += frequency
        node.word = word

    def search(self, word: str) -> bool:
        node = self._find_node(word)
        return node is not None and node.is_end_of_word

    def starts_with(self, prefix: str) -> bool:
        return self._find_node(prefix) is not None

    def autocomplete(self, prefix: str, limit: int = 5) -> List[str]:
        node = self._find_node(prefix)
        if not node:
            return []
        
        results: List[Tuple[int, str]] = []
        self._dfs(node, results)
        
        results.sort(key=lambda x: (-x[0], x[1]))
        return [word for _, word in results[:limit]]

    def _find_node(self, prefix: str) -> TrieNode | None:
        node = self.root
        for char in prefix:
            if char not in node.children:
                return None
            node = node.children[char]
        return node

    def _dfs(self, node: TrieNode, results: List[Tuple[int, str]]) -> None:
        if node.is_end_of_word and node.word is not None:
            results.append((node.frequency, node.word))
        for child in node.children.values():
            self._dfs(child, results)
