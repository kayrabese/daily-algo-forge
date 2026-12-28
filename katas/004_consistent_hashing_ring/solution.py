import hashlib
from bisect import bisect, insort
from typing import Generic, List, TypeVar, Optional

T = TypeVar('T')

class ConsistentHashingRing(Generic[T]):
    def __init__(self, replicas: int = 100):
        if replicas <= 0:
            raise ValueError("Replica count must be greater than 0")
        self.replicas: int = replicas
        self.ring: List[int] = []
        self.hash_to_node: dict[int, T] = {}
        self.nodes: set[T] = set()

    def _hash(self, key: str) -> int:
        return int(hashlib.md5(key.encode('utf-8')).hexdigest(), 16)

    def add_node(self, node: T) -> None:
        if node in self.nodes:
            return
        self.nodes.add(node)
        for i in range(self.replicas):
            virtual_key = f"{node}-{i}"
            h = self._hash(virtual_key)
            insort(self.ring, h)
            self.hash_to_node[h] = node

    def remove_node(self, node: T) -> None:
        if node not in self.nodes:
            return
        self.nodes.remove(node)
        for i in range(self.replicas):
            virtual_key = f"{node}-{i}"
            h = self._hash(virtual_key)
            idx = bisect(self.ring, h) - 1
            if 0 <= idx < len(self.ring) and self.ring[idx] == h:
                del self.ring[idx]
            del self.hash_to_node[h]

    def get_node(self, key: str) -> Optional[T]:
        if not self.ring:
            return None
        h = self._hash(key)
        idx = bisect(self.ring, h)
        if idx == len(self.ring):
            idx = 0
        return self.hash_to_node[self.ring[idx]]
