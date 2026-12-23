class AuditLog:
    def __init__(self):
        self._entries = []

    def role_changed(self, actor, user, old, new, at):
        if old == new:
            return
        self._entries.append({"actor": actor, "user": user, "old": old, "new": new, "at": at})

    def entries(self):
        """Newest first."""
        return sorted(self._entries, key=lambda e: e["at"], reverse=True)
