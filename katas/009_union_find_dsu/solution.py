from typing import Dict, Generic, TypeVar, Hashable

T = TypeVar('T', bound=Hashable)

class DisjointSet(Generic[T]):
    """
    Disjoint Set Union (DSU) / Union-Find data structure implementation
    with Path Compression and Union by Rank optimizations.
    """
    def __init__(self) -> None:
        self.parent: Dict[T, T] = {}
        self.rank: Dict[T, int] = {}
        self._component_count: int = 0

    def make_set(self, item: T) -> None:
        """Creates a new set for the given item if it doesn't already exist."""
        if item not in self.parent:
            self.parent[item] = item
            self.rank[item] = 0
            self._component_count += 1

    def find(self, item: T) -> T:
        """
        Finds the representative of the set containing 'item',
        applying path compression along the way.
        """
        if item not in self.parent:
            raise KeyError(f"{item} not found in Disjoint Set.")
        
        if self.parent[item] != item:
            # Path compression: point directly to the root
            self.parent[item] = self.find(self.parent[item])
        
        return self.parent[item]

    def union(self, item1: T, item2: T) -> bool:
        """
        Unites the sets containing 'item1' and 'item2'.
        Returns True if a merge occurred, False if they were already in the same set.
        """
        self.make_set(item1)
        self.make_set(item2)

        root1 = self.find(item1)
        root2 = self.find(item2)

        if root1 != root2:
            # Union by rank: attach smaller rank tree under root of higher rank tree
            if self.rank[root1] < self.rank[root2]:
                self.parent[root1] = root2
            elif self.rank[root1] > self.rank[root2]:
                self.parent[root2] = root1
            else:
                self.parent[root2] = root1
                self.rank[root1] += 1
            
            self._component_count -= 1
            return True

        return False

    def connected(self, item1: T, item2: T) -> bool:
        """Checks if two items belong to the same set."""
        if item1 not in self.parent or item2 not in self.parent:
            return False
        return self.find(item1) == self.find(item2)

    @property
    def component_count(self) -> int:
        """Returns the current number of disjoint components."""
        return self._component_count
