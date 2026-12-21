
# Refund policy checking tool

def check_policy(order_id: int):
    """
    Check whether an order is eligible for a refund.
    """

    eligible_orders = [1042]

    if order_id in eligible_orders:
        return {
            "order_id": order_id,
            "eligible": True,
            "message": "Order is eligible for refund"
        }

    return {
        "order_id": order_id,
        "eligible": False,
        "message": "Order is not eligible for refund"
    }
