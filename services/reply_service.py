"""Local draft templates. The interface labels drafts and never sends them."""


def suggested_reply(order, is_delayed=False):
    if not order:
        return "Hi! Please share your order ID or tracking number so we can help."
    start = f"Hi {order['customer_name']}! Order {order['order_id']}"
    status = order["status"]
    if status == "packed":
        return start + " is packed and awaiting shipment."
    if status == "shipped":
        reply = start + " has shipped"
        if order.get("courier"):
            reply += " via " + order["courier"]
        if order.get("awb"):
            reply += " (AWB " + order["awb"] + ")"
        reply += "."
        if is_delayed:
            reply += " Sorry for the delay. We can help check the shipment."
        return reply
    if status == "delivered":
        return (start + " is marked delivered. If you haven't received it, "
                "please check with your household or reception. "
                "We can help investigate if it's still missing.")
    if status == "returned":
        return (start + " is marked returned. We're sorry for the inconvenience. "
                "We can help check the return reason and refund options.")
    raise ValueError("Unsupported order status")
