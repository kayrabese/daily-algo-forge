import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

import pytest
from solution import BloomFilter

def simple_hash_1(item: str) -> int:
    return sum(ord(c) for c in item)

def simple_hash_2(item: str) -> int:
    return sum(ord(c) * (i + 1) for i, c in enumerate(item))

def test_bloom_filter_basic():
    hf = [simple_hash_1, simple_hash_2]
    bf = BloomFilter(size=100, hash_functions=hf)
    
    assert "apple" not in bf
    bf.add("apple")
    assert "apple" in bf

def test_bloom_filter_false_negative_freedom():
    hf = [simple_hash_1, simple_hash_2]
    bf = BloomFilter(size=1000, hash_functions=hf)
    
    items = ["elma", "armut", "muz", "cilek", "karpuz"]
    for item in items:
        bf.add(item)
        
    for item in items:
        assert item in bf

def test_invalid_initialization():
    with pytest.raises(ValueError):
        BloomFilter(size=0, hash_functions=[simple_hash_1])
        
    with pytest.raises(ValueError):
        BloomFilter(size=100, hash_functions=[])

def test_bit_array_bounds():
    # Test hashing values larger than size
    def large_hash(item: str) -> int:
        return 999999
        
    bf = BloomFilter(size=10, hash_functions=[large_hash])
    bf.add("test")
    assert bf._bit_array[999999 % 10] == 1
    assert "test" in bf
