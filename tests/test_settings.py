from api.settings import rate_limit_settings


def test_defaults_and_overrides():
    assert rate_limit_settings({}) == (100, 60)
    assert rate_limit_settings({"RATE_LIMIT": "20"}) == (20, 60)
