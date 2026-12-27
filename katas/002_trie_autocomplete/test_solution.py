import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

import pytest
from solution import Trie


def test_insert_and_search() -> None:
    trie = Trie()
    trie.insert("apple", 5)
    trie.insert("app", 10)

    assert trie.search("apple") is True
    assert trie.search("app") is True
    assert trie.search("appl") is False
    assert trie.search("banana") is False


def test_starts_with() -> None:
    trie = Trie()
    trie.insert("programming")
    trie.insert("pro")
    trie.insert("programmer")

    assert trie.starts_with("prog") is True
    assert trie.starts_with("pro") is True
    assert trie.starts_with("python") is False
    assert trie.starts_with("") is True


def test_autocomplete_ranking_and_limit() -> None:
    trie = Trie()
    trie.insert("car", 2)
    trie.insert("card", 10)
    trie.insert("cart", 5)
    trie.insert("carpet", 10)
    trie.insert("cat", 20)

    # "car" oneki ile baslayanlar: car (2), card (10), cart (5), carpet (10)
    # Frekansa gore azalan (-10), alfabetik artan siralamaya gore:
    # card (10, 'card'), carpet (10, 'carpet'), cart (5, 'cart'), car (2, 'car')
    suggestions = trie.autocomplete("car", limit=3)
    assert suggestions == ["card", "carpet", "cart"]

    # Limit 0 veya negatif kontrolu
    assert trie.autocomplete("car", limit=0) == []

    # Olmayan onek kontrolu
    assert trie.autocomplete("dog") == []


def test_edge_cases() -> None:
    trie = Trie()
    # Bos ekleme ve arama
    trie.insert("", 5)
    assert trie.search("") is False
    assert trie.starts_with("") is True

    # Ayni kelimeyi tekrar ekleme (frekans toplami)
    trie.insert("test", 3)
    trie.insert("test", 7)
    node = trie.root.children["t"].children["e"].children["s"].children["t"]
    assert node.frequency == 10
    assert trie.search("test") is True
