from billing.receipt import build_receipt


def on_payment(payment, order, send):
    if payment["status"] != "succeeded":
        return False
    send(order["email"], build_receipt(order))
    return True
