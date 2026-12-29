from typing import List, Callable, Any

class BloomFilter:
    def __init__(self, size: int, hash_functions: List[Callable[[Any], int]]) -> None:
        if size <= 0:
            raise ValueError("Boyut pozitif olmalidir.")
        if not hash_functions:
            raise ValueError("En az bir hash fonksiyonu gereklidir.")
        
        self._size = size
        self._hash_funcs = hash_functions
        self._bit_array = [0] * size

    def add(self, item: Any) -> None:
        for h_func in self._hash_funcs:
            index = h_func(item) % self._size
            self._bit_array[index] = 1

    def __contains__(self, item: Any) -> bool:
        for h_func in self._hash_funcs:
            index = h_func(item) % self._size
            if self._bit_array[index] == 0:
                return False
        return True

    @property
    def size(self) -> int:
        return self._size
