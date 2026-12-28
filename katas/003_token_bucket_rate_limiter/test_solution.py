import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

import pytest
from solution import TokenBucketRateLimiter

def test_initial_state():
    limiter = TokenBucketRateLimiter(capacity=10, refill_rate=1.0)
    assert limiter.get_token_count() == 10.0

def test_consume_success_and_fail():
    current_time = 0.0
    limiter = TokenBucketRateLimiter(capacity=5, refill_rate=2.0, time_func=lambda: current_time)
    
    assert limiter.consume(3) is True
    assert limiter.get_token_count() == 2.0
    
    assert limiter.consume(3) is False
    assert limiter.get_token_count() == 2.0

def test_token_refill_over_time():
    current_time = 0.0
    limiter = TokenBucketRateLimiter(capacity=10, refill_rate=5.0, time_func=lambda: current_time)
    
    assert limiter.consume(10) is True
    assert limiter.get_token_count() == 0.0
    
    current_time = 2.0
    assert limiter.get_token_count() == 10.0
    
    current_time = 3.0
    assert limiter.consume(6) is True
    assert pytest.approx(limiter.get_token_count(), 0.01) == 4.0

def test_edge_cases():
    current_time = 100.0
    limiter = TokenBucketRateLimiter(capacity=5, refill_rate=1.0, time_func=lambda: current_time)
    
    assert limiter.consume(0) is True
    assert limiter.consume(6) is False
    
    current_time = 105.0
    assert limiter.consume(5) is True
    assert limiter.consume(1) is False
