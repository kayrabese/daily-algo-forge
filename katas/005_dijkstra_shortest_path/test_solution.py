import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

import pytest
from solution import DijkstraGraph

def test_shortest_path_normal():
    g = DijkstraGraph()
    g.add_edge('A', 'B', 4.0)
    g.add_edge('A', 'C', 2.0)
    g.add_edge('C', 'B', 1.0)
    g.add_edge('B', 'D', 5.0)
    g.add_edge('C', 'D', 8.0)

    dist, path = g.shortest_path('A', 'D')
    assert dist == 8.0
    assert path == ['A', 'C', 'B', 'D']

def test_shortest_path_same_node():
    g = DijkstraGraph()
    dist, path = g.shortest_path('A', 'A')
    assert dist == 0.0
    assert path == ['A']

def test_shortest_path_disconnected():
    g = DijkstraGraph()
    g.add_edge('A', 'B', 1.0)
    g.add_edge('C', 'D', 2.0)

    dist, path = g.shortest_path('A', 'D')
    assert dist == float('inf')
    assert path == []

def test_negative_weight_exception():
    g = DijkstraGraph()
    with pytest.raises(ValueError):
        g.add_edge('A', 'B', -1.5)
