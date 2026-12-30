import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

import pytest
from solution import TopologicalSorter


def test_basic_topological_sort():
    nodes = ["A", "B", "C", "D"]
    edges = [("A", "C"), ("B", "C"), ("C", "D")]
    sorter = TopologicalSorter(nodes, edges)
    result = sorter.sort()
    
    assert result.index("A") < result.index("C")
    assert result.index("B") < result.index("C")
    assert result.index("C") < result.index("D")
    assert len(result) == 4


def test_cycle_detection():
    nodes = ["A", "B", "C"]
    edges = [("A", "B"), ("B", "C"), ("C", "A")]
    sorter = TopologicalSorter(nodes, edges)
    
    with pytest.raises(ValueError, match="döngü"):
        sorter.sort()


def test_disconnected_graph():
    nodes = ["A", "B", "C", "D"]
    edges = [("A", "B")]
    sorter = TopologicalSorter(nodes, edges)
    result = sorter.sort()
    
    assert len(result) == 4
    assert set(result) == set(nodes)
    assert result.index("A") < result.index("B")


def test_empty_graph():
    nodes = []
    edges = []
    sorter = TopologicalSorter(nodes, edges)
    result = sorter.sort()
    assert result == []
