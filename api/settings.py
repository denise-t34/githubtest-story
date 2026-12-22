def rate_limit_settings(env):
    """Return (limit, window in seconds), with defaults."""
    limit = int(env.get("RATE_LIMIT", 100))
    window = int(env.get("RATE_LIMIT_WINDOW", 60))
    if limit < 1 or window < 1:
        raise ValueError("rate limit and window must be at least 1")
    return limit, window
