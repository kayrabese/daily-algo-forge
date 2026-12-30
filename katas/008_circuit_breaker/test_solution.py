import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

import pytest
from solution import CircuitBreaker, CircuitState, CircuitBreakerError

class MockClock:
    def __init__(self, start_time: float = 0.0):
        self.current_time = start_time

    def __call__(self) -> float:
        return self.current_time

    def advance(self, seconds: float):
        self.current_time += seconds

def test_initial_state():
    clock = MockClock()
    cb = CircuitBreaker(failure_threshold=2, recovery_timeout=10.0, time_fn=clock)
    assert cb.state == CircuitState.CLOSED

def test_trip_to_open():
    clock = MockClock()
    cb = CircuitBreaker(failure_threshold=2, recovery_timeout=10.0, time_fn=clock)

    def failing_func():
        raise ValueError("Fail")

    with pytest.raises(ValueError):
        cb.call(failing_func)
    assert cb.state == CircuitState.CLOSED

    with pytest.raises(ValueError):
        cb.call(failing_func)
    assert cb.state == CircuitState.OPEN

    with pytest.raises(CircuitBreakerError):
        cb.call(lambda: "success")

def test_recovery_to_half_open_and_closed():
    clock = MockClock(0.0)
    cb = CircuitBreaker(failure_threshold=1, recovery_timeout=5.0, time_fn=clock)

    def failing_func():
        raise ValueError("Fail")

    with pytest.raises(ValueError):
        cb.call(failing_func)
    assert cb.state == CircuitState.OPEN

    clock.advance(6.0)
    assert cb.state == CircuitState.HALF_OPEN

    def success_func():
        return "ok"

    res = cb.call(success_func)
    assert res == "ok"
    assert cb.state == CircuitState.CLOSED

def test_half_open_failure_returns_to_open():
    clock = MockClock(0.0)
    cb = CircuitBreaker(failure_threshold=1, recovery_timeout=5.0, time_fn=clock)

    with pytest.raises(ValueError):
        cb.call(lambda: (_ for _ in ()).throw(ValueError))

    assert cb.state == CircuitState.OPEN
    clock.advance(6.0)
    assert cb.state == CircuitState.HALF_OPEN

    with pytest.raises(ValueError):
        cb.call(lambda: (_ for _ in ()).throw(ValueError))

    assert cb.state == CircuitState.OPEN
