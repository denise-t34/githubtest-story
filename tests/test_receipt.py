from billing.notify import on_payment

ORDER = {"id": 7, "email": "customer@example.com", "tax_cents": 80,
         "items": [{"name": "Mug", "cents": 1000}]}


def test_receipt_only_on_success():
    sent = []
    assert not on_payment({"status": "failed"}, ORDER, lambda *a: sent.append(a))
    assert on_payment({"status": "succeeded"}, ORDER, lambda *a: sent.append(a))
    assert len(sent) == 1 and "Total: 10.80" in sent[0][1]
