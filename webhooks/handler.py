class WebhookHandler:
    def __init__(self, create_order):
        self._create_order = create_order
        self._seen = set()

    def handle(self, event):
        """Create an order once per event ID. Returns False for a repeat."""
        if event["id"] in self._seen:
            return False
        self._create_order(event["payload"])
        self._seen.add(event["id"])
        return True
