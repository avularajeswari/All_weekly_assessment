
# Order details tool

def get_order(order_id: int):
    """
    Retrieve order information using order_id.
    """

    orders = {
        1042: {
            "order_id": 1042,
            "customer_id": 5,
            "product": "Laptop",
            "amount": 50000,
            "status": "Delivered"
        }
    }

    order = orders.get(order_id)

    if order:
        return order

    return {"error": "Order not found"}
