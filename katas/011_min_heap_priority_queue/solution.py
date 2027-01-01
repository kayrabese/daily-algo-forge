from typing import Any, List, Optional


class MinHeap:
    """
    heapq modulu kullanilmadan, dizi tabanli sift-up ve sift-down
    operasyonlariyla gerceklestirilmis Binary Min-Heap (Ikili Min-Yigin).
    """

    def __init__(self) -> None:
        self._heap: List[Any] = []

    def __len__(self) -> int:
        return len(self._heap)

    def __bool__(self) -> bool:
        return len(self._heap) > 0

    def _parent(self, index: int) -> int:
        return (index - 1) // 2

    def _left_child(self, index: int) -> int:
        return 2 * index + 1

    def _right_child(self, index: int) -> int:
        return 2 * index + 2

    def _swap(self, i: int, j: int) -> None:
        self._heap[i], self._heap[j] = self._heap[j], self._heap[i]

    def _sift_up(self, index: int) -> None:
        while index > 0:
            parent_idx = self._parent(index)
            if self._heap[index] < self._heap[parent_idx]:
                self._swap(index, parent_idx)
                index = parent_idx
            else:
                break

    def _sift_down(self, index: int) -> None:
        length = len(self._heap)
        while self._left_child(index) < length:
            left = self._left_child(index)
            right = self._right_child(index)
            smallest = index

            if self._heap[left] < self._heap[smallest]:
                smallest = left

            if right < length and self._heap[right] < self._heap[smallest]:
                smallest = right

            if smallest != index:
                self._swap(index, smallest)
                index = smallest
            else:
                break

    def push(self, item: Any) -> None:
        """Yigina yeni bir eleman ekler."""
        self._heap.append(item)
        self._sift_up(len(self._heap) - 1)

    def pop(self) -> Any:
        """Yigindaki en kucuk elemani cikarir ve dondurur."""
        if not self._heap:
            raise IndexError("pop from empty min-heap")
        
        root = self._heap[0]
        last_item = self._heap.pop()
        
        if self._heap:
            self._heap[0] = last_item
            self._sift_down(0)
            
        return root

    def peek(self) -> Any:
        """Yigindaki en kucuk elemani cikarmadan dondurur."""
        if not self._heap:
            raise IndexError("peek from empty min-heap")
        return self._heap[0]
