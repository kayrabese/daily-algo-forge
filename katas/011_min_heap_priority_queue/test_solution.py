import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

import pytest
from solution import MinHeap


def test_min_heap_basic():
    heap = MinHeap()
    assert len(heap) == 0
    assert not heap

    heap.push(5)
    heap.push(3)
    heap.push(8)
    heap.push(1)

    assert len(heap) == 4
    assert heap.peek() == 1

    assert heap.pop() == 1
    assert heap.pop() == 3
    assert heap.pop() == 5
    assert heap.pop() == 8
    assert len(heap) == 0


def test_min_heap_empty_errors():
    heap = MinHeap()
    with pytest.raises(IndexError):
        heap.pop()
    with pytest.raises(IndexError):
        heap.peek()


def test_min_heap_duplicates():
    heap = MinHeap()
    items = [10, 10, 5, 5, 2, 2, 1, 1]
    for item in items:
        heap.push(item)

    sorted_items = []
    while heap:
        sorted_items.append(heap.pop())

    assert sorted_items == [1, 1, 2, 2, 5, 5, 10, 10]


def test_min_heap_random_data():
    heap = MinHeap()
    import random
    rng = random.Random(42)
    data = [rng.randint(-1000, 1000) for _ in range(500)]
    
    for num in data:
        heap.push(num)

    sorted_data = sorted(data)
    result = []
    while heap:
        result.append(heap.pop())

    assert result == sorted_data
