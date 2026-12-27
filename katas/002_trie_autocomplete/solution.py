from typing import Dict, List, Tuple


class TrieNode:
    def __init__(self) -> None:
        self.children: Dict[str, 'TrieNode'] = {}
        self.is_end_of_word: bool = False
        self.frequency: int = 0
        self.word: str | None = None


class Trie:
    def __init__(self) -> None:
        self.root = TrieNode()

    def insert(self, word: str, frequency: int = 1) -> None:
        if not word:
            return
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        
        if node.is_end_of_word:
            node.frequency += frequency
        else:
            node.is_end_of_word = True
            node.frequency = frequency
            node.word = word

    def search(self, word: str) -> bool:
        if not word:
            return False
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_end_of_word

    def starts_with(self, prefix: str) -> bool:
        if not prefix:
            return True
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True

    def autocomplete(self, prefix: str, limit: int = 5) -> List[str]:
        if limit <= 0:
            return []

        node = self.root
        for char in prefix:
            if char not in node.children:
                return []
            node = node.children[char]

        results: List[Tuple[int, str]] = []

        def dfs(current_node: TrieNode) -> None:
            if current_node.is_end_of_word and current_node.word is not None:
                results.append((current_node.frequency, current_node.word))
            for child_node in current_node.children.values():
                dfs(child_node)

        dfs(node)

        # Frekansa gore azalan, alfabetik olarak artan siralamaya gore sirala
        results.sort(key=lambda x: (-x[0], x[1]))

        return [word for _, word in results[:limit]]
