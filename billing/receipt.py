def build_receipt(order):
    lines = [f"Receipt for order {order['id']}"]
    lines += [f"{i['name']}: {i['cents'] / 100:.2f}" for i in order["items"]]
    total = sum(i["cents"] for i in order["items"]) + order["tax_cents"]
    lines += [f"Tax: {order['tax_cents'] / 100:.2f}", f"Total: {total / 100:.2f}"]
    return "\n".join(lines)
