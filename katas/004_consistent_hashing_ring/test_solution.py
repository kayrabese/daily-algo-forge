import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

import pytest
from solution import ConsistentHashingRing

def test_empty_ring():
    ring = ConsistentHashingRing(replicas=10)
    assert ring.get_node("test_key") is None

def test_single_node_routing():
    ring = ConsistentHashingRing(replicas=10)
    ring.add_node("NodeA")
    assert ring.get_node("any_key") == "NodeA"

def test_node_addition_and_distribution():
    ring = ConsistentHashingRing(replicas=50)
    ring.add_node("NodeA")
    ring.add_node("NodeB")
    
    nodes = {ring.get_node(f"key_{i}") for i in range(100)}
    assert "NodeA" in nodes
    assert "NodeB" in nodes

def test_node_removal():
    ring = ConsistentHashingRing(replicas=20)
    ring.add_node("NodeA")
    ring.add_node("NodeB")
    
    ring.remove_node("NodeA")
    
    for i in range(50):
        assert ring.get_node(f"key_{i}") == "NodeB"

def test_invalid_replicas():
    with pytest.raises(ValueError):
        ConsistentHashingRing(replicas=0)
