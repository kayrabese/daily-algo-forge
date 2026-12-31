import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from solution import DisjointSet
import pytest

def test_disjoint_set_basic() -> None:
    dsu = DisjointSet()
    assert dsu.component_count == 0

    dsu.union(1, 2)
    dsu.union(2, 3)
    dsu.union(4, 5)

    assert dsu.component_count == 2
    assert dsu.connected(1, 3) is True
    assert dsu.connected(1, 5) is False

    # Re-unioning should not change component count
    assert dsu.union(1, 3) is False
    assert dsu.component_count == 2

def test_disjoint_set_strings() -> None:
    dsu = DisjointSet[str]()
    dsu.union("A", "B")
    dsu.union("B", "C")
    dsu.union("D", "E")

    assert dsu.find("C") == dsu.find("A")
    assert dsu.find("E") == "D"

def test_disjoint_set_errors_and_edge_cases() -> None:
    dsu = DisjointSet[int]()
    with pytest.raises(KeyError):
        dsu.find(99)

    assert dsu.connected(10, 20) is False

def test_path_compression() -> None:
    dsu = DisjointSet[int]()
    # Create a linear chain: 0-1-2-3-4
    for i in range(4):
        dsu.union(i, i + 1)

    # Accessing find(4) should compress the path for all elements along the way
    assert dsu.find(4) == dsu.find(0)
    
    # Path compression check: parent of intermediate nodes should point directly to root
    for i in range(5):
        assert dsu.parent[i] == dsu.find(0)
