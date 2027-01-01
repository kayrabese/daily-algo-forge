import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from solution import levenshtein_distance


def test_exact_match():
    assert levenshtein_distance("python", "python") == 0
    assert levenshtein_distance("", "") == 0


def test_insertions_and_deletions():
    assert levenshtein_distance("cat", "cats") == 1
    assert levenshtein_distance("kitten", "sitting") == 3
    assert levenshtein_distance("", "abc") == 3
    assert levenshtein_distance("abc", "") == 3


def test_substitutions():
    assert levenshtein_distance("book", "back") == 2
    assert levenshtein_distance("sunday", "saturday") == 3


def test_edge_cases():
    assert levenshtein_distance("a", "b") == 1
    assert levenshtein_distance("a", "ab") == 1
    assert levenshtein_distance("abcde", "fghij") == 5
