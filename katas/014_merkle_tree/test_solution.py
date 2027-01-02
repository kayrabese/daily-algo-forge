import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

import pytest
from solution import MerkleTree, sha256_hash


def test_merkle_single_element():
    txs = [b"transaction_1"]
    tree = MerkleTree(txs)
    root = tree.get_root()
    # Tek elemanlı ağaçlarda __init__ içinde zaten sha256_hash(tx) yaprak oluşturur,
    # root doğrudan o yaprak düğümün hash değeridir (tek eleman olduğundan üst seviyeye çıkmaz).
    expected_root = sha256_hash(b"transaction_1")
    
    assert root == expected_root
    
    proof = tree.get_proof(0)
    assert proof == []
    assert MerkleTree.verify_proof(b"transaction_1", proof, root) is True


def test_merkle_multiple_elements():
    txs = [b"tx1", b"tx2", b"tx3", b"tx4"]
    tree = MerkleTree(txs)
    root = tree.get_root()
    
    for i in range(len(txs)):
        proof = tree.get_proof(i)
        assert MerkleTree.verify_proof(txs[i], proof, root) is True


def test_merkle_odd_elements():
    txs = [b"tx1", b"tx2", b"tx3"]
    tree = MerkleTree(txs)
    root = tree.get_root()
    
    for i in range(len(txs)):
        proof = tree.get_proof(i)
        assert MerkleTree.verify_proof(txs[i], proof, root) is True


def test_merkle_invalid_proof():
    txs = [b"tx1", b"tx2", b"tx3", b"tx4"]
    tree = MerkleTree(txs)
    root = tree.get_root()
    
    proof = tree.get_proof(0)
    
    # Yanlış veri ile doğrulama denemesi
    assert MerkleTree.verify_proof(b"wrong_tx", proof, root) is False


def test_index_out_of_bounds():
    txs = [b"tx1", b"tx2"]
    tree = MerkleTree(txs)
    
    with pytest.raises(IndexError):
        tree.get_proof(5)
    with pytest.raises(IndexError):
        tree.get_proof(-1)


def test_empty_transactions():
    with pytest.raises(ValueError):
        MerkleTree([])
