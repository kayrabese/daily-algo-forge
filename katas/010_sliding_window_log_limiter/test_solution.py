import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from solution import SlidingWindowRateLimiter
import pytest

def test_basic_rate_limiting():
    current_time = 100.0
    def mock_time():
        return current_time

    limiter = SlidingWindowRateLimiter(limit=2, window_size=10.0, time_func=mock_time)

    # 1. İstek (İzin verilmeli, kalan: 1)
    allowed, remaining = limiter.is_allowed("user_1")
    assert allowed is True
    assert remaining == 1

    # 2. İstek (İzin verilmeli, kalan: 0)
    allowed, remaining = limiter.is_allowed("user_1")
    assert allowed is True
    assert remaining == 0

    # 3. İstek (Sınır aşıldı, reddedilmeli)
    allowed, remaining = limiter.is_allowed("user_1")
    assert allowed is False
    assert remaining == 0

def test_sliding_window_expiration():
    current_time = 100.0
    def mock_time():
        return current_time

    limiter = SlidingWindowRateLimiter(limit=2, window_size=10.0, time_func=mock_time)

    # 2 istek yap ve kotayı doldur
    assert limiter.is_allowed("user_2")[0] is True
    assert limiter.is_allowed("user_2")[0] is True
    assert limiter.is_allowed("user_2")[0] is False

    # Zamanı pencere dışına taşı (10.1 saniye ileri)
    current_time = 110.1
    
    # Yeni istek başarılı olmalı
    allowed, remaining = limiter.is_allowed("user_2")
    assert allowed is True
    assert remaining == 1

def test_multiple_clients_isolation():
    current_time = 50.0
    def mock_time():
        return current_time

    limiter = SlidingWindowRateLimiter(limit=1, window_size=5.0, time_func=mock_time)

    # A kullanıcısı için kota dolumu
    assert limiter.is_allowed("client_A")[0] is True
    assert limiter.is_allowed("client_A")[0] is False

    # B kullanıcısı etkilenmemeli
    assert limiter.is_allowed("client_B")[0] is True

def test_edge_case_exact_boundary():
    current_time = 200.0
    def mock_time():
        return current_time

    limiter = SlidingWindowRateLimiter(limit=1, window_size=10.0, time_func=mock_time)

    assert limiter.is_allowed("user_3")[0] is True
    
    # Tam sınırda (200.0 + 10.0 = 210.0)
    current_time = 210.0
    # 200.0 logu hala window_start (200.0) değerinden büyük veya eşit değil mi? 
    # window_start = 210.0 - 10.0 = 200.0. logs[0] = 200.0. 
    # Koşul: logs[0] <= window_start (200.0 <= 200.0) -> True, temizlenir.
    allowed, remaining = limiter.is_allowed("user_3")
    assert allowed is True
