from api.middleware import limit_response
from api.rate_limit import RateLimiter


def test_limit_is_per_key_and_resets():
    limiter = RateLimiter(limit=1, window=60)
    assert limit_response(limiter, "a", 10) is None
    assert limit_response(limiter, "a", 20) == {"status": 429, "headers": {"Retry-After": "40"}}
    assert limit_response(limiter, "b", 20) is None
    assert limit_response(limiter, "a", 60) is None
