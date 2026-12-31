from typing import Dict, List, Tuple, Callable

class SlidingWindowRateLimiter:
    def __init__(self, limit: int, window_size: float, time_func: Callable[[], float] = None):
        self.limit = limit
        self.window_size = window_size
        self._time_func = time_func if time_func else __import__('time').time
        self.client_logs: Dict[str, List[float]] = {}

    def is_allowed(self, client_id: str) -> Tuple[bool, int]:
        current_time = self._time_func()
        window_start = current_time - self.window_size

        if client_id not in self.client_logs:
            self.client_logs[client_id] = []

        # Eski logları temizle (Kayan pencere)
        logs = self.client_logs[client_id]
        while logs and logs[0] <= window_start:
            logs.pop(0)

        current_count = len(logs)
        if current_count < self.limit:
            logs.append(current_time)
            remaining = self.limit - len(logs)
            return True, remaining
        else:
            return False, 0
