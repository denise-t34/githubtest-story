import math


class RateLimiter:
    """Fixed-window limiter, counted per API key."""

    def __init__(self, limit=100, window=60):
        self.limit, self.window = limit, window
        self._counts = {}

    def check(self, key, now):
        """Return (allowed, seconds until the window resets)."""
        start = math.floor(now / self.window) * self.window
        seen_start, count = self._counts.get(key, (start, 0))
        if seen_start != start:
            count = 0
        allowed = count < self.limit
        self._counts[key] = (start, count + allowed)
        return allowed, 0 if allowed else math.ceil(start + self.window - now)
