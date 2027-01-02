from typing import Any, Dict, Optional, Tuple


class Node:
    def __init__(self, key: int, value: Any):
        self.key = key
        self.value = value
        self.freq: int = 1
        self.prev: Optional['Node'] = None
        self.next: Optional['Node'] = None


class DoublyLinkedList:
    def __init__(self):
        self.head = Node(0, 0)
        self.tail = Node(0, 0)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.size = 0

    def add_node(self, node: Node) -> None:
        prev_node = self.tail.prev
        prev_node.next = node
        node.prev = prev_node
        node.next = self.tail
        self.tail.prev = node
        self.size += 1

    def remove_node(self, node: Node) -> None:
        node.prev.next = node.next
        node.next.prev = node.prev
        self.size -= 1

    def pop_head(self) -> Optional[Node]:
        if self.size == 0:
            return None
        node = self.head.next
        self.remove_node(node)
        return node


class LFUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.min_freq = 0
        self.cache: Dict[int, Node] = {}
        self.freq_map: Dict[int, DoublyLinkedList] = {}

        if self.capacity <= 0:
            raise ValueError("Capacity must be greater than 0")

    def _update_freq(self, node: Node) -> None:
        current_freq = node.freq
        freq_list = self.freq_map[current_freq]
        freq_list.remove_node(node)

        if current_freq == self.min_freq and freq_list.size == 0:
            self.min_freq += 1

        node.freq += 1
        if node.freq not in self.freq_map:
            self.freq_map[node.freq] = DoublyLinkedList()
        
        self.freq_map[node.freq].add_node(node)

    def get(self, key: int) -> Any:
        if key not in self.cache:
            return -1
        
        node = self.cache[key]
        self._update_freq(node)
        return node.value

    def put(self, key: int, value: Any) -> None:
        if self.capacity == 0:
            return

        if key in self.cache:
            node = self.cache[key]
            node.value = value
            self._update_freq(node)
            return

        if len(self.cache) >= self.capacity:
            min_freq_list = self.freq_map[self.min_freq]
            evict_node = min_freq_list.pop_head()
            if evict_node:
                del self.cache[evict_node.key]

        new_node = Node(key, value)
        self.cache[key] = new_node
        self.min_freq = 1
        if 1 not in self.freq_map:
            self.freq_map[1] = DoublyLinkedList()
        self.freq_map[1].add_node(new_node)
