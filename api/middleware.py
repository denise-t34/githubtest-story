def limit_response(limiter, key, now):
    """Return a 429 response, or None if the request may continue."""
    allowed, retry_after = limiter.check(key, now)
    if allowed:
        return None
    return {"status": 429, "headers": {"Retry-After": str(retry_after)}}
