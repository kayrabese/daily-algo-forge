import time
from enum import Enum
from typing import Callable, Any, Optional

class CircuitState(Enum):
    CLOSED = "CLOSED"
    OPEN = "OPEN"
    HALF_OPEN = "HALF_OPEN"

class CircuitBreakerError(Exception):
    pass

class CircuitBreaker:
    def __init__(
        self,
        failure_threshold: int = 3,
        recovery_timeout: float = 5.0,
        expected_exception: type = Exception,
        time_fn: Callable[[], float] = time.time
    ):
        self.failure_threshold = failure_threshold
        self.recovery_timeout = recovery_timeout
        self.expected_exception = expected_exception
        self.time_fn = time_fn

        self._state = CircuitState.CLOSED
        self._failure_count = 0
        self._last_state_change = self.time_fn()

    @property
    def state(self) -> CircuitState:
        self._check_state_transition()
        return self._state

    def _check_state_transition(self) -> None:
        now = self.time_fn()
        if self._state == CircuitState.OPEN:
            if now - self._last_state_change >= self.recovery_timeout:
                self._state = CircuitState.HALF_OPEN
                self._last_state_change = now

    def call(self, func: Callable[..., Any], *args: Any, **kwargs: Any) -> Any:
        self._check_state_transition()

        if self._state == CircuitState.OPEN:
            raise CircuitBreakerError("Circuit Breaker is OPEN")

        try:
            result = func(*args, **kwargs)
        except self.expected_exception as e:
            self._handle_failure()
            raise e
        else:
            self._handle_success()
            return result

    def _handle_failure(self) -> None:
        self._failure_count += 1
        self._last_state_change = self.time_fn()
        if self._state == CircuitState.HALF_OPEN:
            self._state = CircuitState.OPEN
        elif self._state == CircuitState.CLOSED and self._failure_count >= self.failure_threshold:
            self._state = CircuitState.OPEN

    def _handle_success(self) -> None:
        if self._state == CircuitState.HALF_OPEN:
            self._state = CircuitState.CLOSED
            self._failure_count = 0
            self._last_state_change = self.time_fn()
        elif self._state == CircuitState.CLOSED:
            self._failure_count = 0
