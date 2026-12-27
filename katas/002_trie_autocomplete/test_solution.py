import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

import pytest
from solution import TrieAutocomplete

def test_insert_and_search() -> None:
    trie = TrieAutocomplete()
    trie.insert("apple", 5)
    trie.insert("app", 2)
    
    assert trie.search("apple") is True
    assert trie.search("app") is True
    assert trie.search("appl") is False
    assert trie.search("banana") is False

def test_starts_with() -> None:
    trie = TrieAutocomplete()
    trie.insert("programming")
    trie.insert("program")
    
    assert trie.starts_with("pro") is True
    assert trie.starts_with("program") is True
    assert trie.starts_with("python") is False

def test_autocomplete_frequency_and_lexicographical() -> None:
    trie = TrieAutocomplete()
    trie.insert("car", 2)
    trie.insert("card", 5)
    trie.insert("cart", 5)
    trie.insert("care", 1)
    
    # Önek "car" ile başlayanlar:
    # "card": 5
    # "cart": 5
    # "car": 2
    # "care": 1
    # Beklenen sıralama (frekans azalan, kelime artan):
    # 1. "card" (freq 5)
    # 2. "cart" (freq 5)
    # 3. "car" (freq 2)
    suggestions = trie.autocomplete("car", limit=3)
    assert suggestions == ["card", "cart", "car"]

def test_edge_cases() -> None:
    trie = TrieAutocomplete()
    assert trie.autocomplete("nonexistent") == []
    assert trie.search("") is False
    assert trie.starts_with("") is True
    
    trie.insert("test", 10)
    trie.insert("test", 5)  # Frekans birikmeli
    node = trie._find_node("test")
    assert node is not None
    assert node.frequency == 15
