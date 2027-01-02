import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

import pytest
from solution import LFUCache


def test_lfu_basic():
    cache = LFUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.get(1) == 1  # 1'in frekansı artar
    cache.put(3, 3)     # 2 en az kullanılan (frekans 1), tahliye edilir
    assert cache.get(2) == -1 # 2 bulunmamalı
    assert cache.get(3) == 3  # 3 bulunmalı
    cache.put(4, 4)     # 1 ve 3 arasından en az kullanılan 1 (çünkü 3 az önce çağrıldı), 1 tahliye edilir
    assert cache.get(1) == -1
    assert cache.get(3) == 3
    assert cache.get(4) == 4


def test_lfu_capacity_one():
    cache = LFUCache(1)
    cache.put(1, 10)
    assert cache.get(1) == 10
    cache.put(2, 20)
    assert cache.get(1) == -1
    assert cache.get(2) == 20


def test_lfu_update_existing_key():
    cache = LFUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    cache.put(1, 10)  # Değer güncellenir ve frekans artar
    cache.put(3, 3)   # 2 tahliye edilmeli çünkü 1 güncellendi ve frekansı arttı
    assert cache.get(2) == -1
    assert cache.get(1) == 10
    assert cache.get(3) == 3


def test_lfu_invalid_capacity():
    with pytest.raises(ValueError):
        LFUCache(0)
