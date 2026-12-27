import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

import pytest
from solution import LRUCache

def test_lru_basic_operations():
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.get(1) == 1
    
    # Accessing 1 makes 2 the LRU
    cache.put(3, 3)
    assert cache.get(2) == -1
    assert cache.get(3) == 3

def test_lru_capacity_one():
    cache = LRUCache(1)
    cache.put(1, 10)
    assert cache.get(1) == 10
    cache.put(2, 20)
    assert cache.get(1) == -1
    assert cache.get(2) == 20

def test_lru_update_existing():
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    cache.put(1, 10)  # Update key 1
    assert cache.get(1) == 10
    
    # Key 2 should be LRU now, adding 3 should evict 2
    cache.put(3, 3)
    assert cache.get(2) == -1
    assert cache.get(3) == 3
    assert cache.get(1) == 10

def test_invalid_capacity():
    with pytest.raises(ValueError):
        LRUCache(0)
    with pytest.raises(ValueError):
        LRUCache(-5)
