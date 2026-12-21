def classify_request(user_message):
    """
    Identify the request type and select a specialist agent.
    """

    message = user_message.lower()

    refund_keywords = [
        "refund",
        "money back",
        "return my order",
        "return this product",
        "cancel and refund"
    ]

    order_keywords = [
        "track my order",
        "order status",
        "where is my order",
        "delivery status",
        "shipped",
        "delivery date",
        "when will my order arrive"
    ]

    # Check refund requests first
    if any(keyword in message for keyword in refund_keywords):
        return "refund"

    # Check order-status requests
    if any(keyword in message for keyword in order_keywords):
        return "order-status"

    # Anything else goes to the general-info agent
    return "general-info"