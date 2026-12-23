from audit.log import AuditLog


def test_newest_first_and_no_empty_changes():
    log = AuditLog()
    log.role_changed("ana", "sam", "user", "admin", 1)
    log.role_changed("ana", "sam", "admin", "admin", 2)
    log.role_changed("ana", "kim", "user", "pm", 3)
    assert [e["user"] for e in log.entries()] == ["kim", "sam"]
