from webhooks.handler import WebhookHandler


def test_repeat_is_ignored():
    orders = []
    handler = WebhookHandler(orders.append)
    event = {"id": "evt_1", "payload": {"total": 10}}
    assert handler.handle(event)
    assert not handler.handle(event)
    assert len(orders) == 1
