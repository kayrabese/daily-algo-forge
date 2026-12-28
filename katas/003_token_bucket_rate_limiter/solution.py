import math
from typing import Callable

class TokenBucketRateLimiter:
    def __init__(self, capacity: int, refill_rate: float, time_func: Callable[[], float] = lambda: 0.0) -> None:
        self.capacity: int = capacity
        self.refill_rate: float = refill_rate
        self.time_func: Callable[[], float] = time_func
        
        self.tokens: float = float(capacity)
        self.last_refill: float = self.time_func()

    def _refill(self) -> None:
        now: float = self.time_func()
        elapsed: float = now - self.last_refill
        if elapsed > 0:
            tokens_to_add: float = elapsed * self.refill_rate
            self.tokens = min(float(self.capacity), self.tokens + tokens_to_add)
            self.last_refill = now

    def consume(self, tokens: int = 1) -> bool:
        if tokens <= 0:
            return True
        if tokens > self.capacity:
            return False
            
        self._refill()
        
        if self.tokens >= tokens:
            self.tokens -= tokens
            return True
        return False

    def get_token_count(self) -> float:
        self._refill()
        return self.tokens
