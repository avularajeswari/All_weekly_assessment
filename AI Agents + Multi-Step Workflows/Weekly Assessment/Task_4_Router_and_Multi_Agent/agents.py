def refund_agent(user_message):
    """Handle refund-related requests."""

    return (
        "Refund Agent: I can help with your refund request. "
        "Please provide your order ID so I can check the refund policy."
    )


def order_status_agent(user_message):
    """Handle order tracking and delivery questions."""

    return (
        "Order Status Agent: I can help track your order. "
        "Please provide your order ID to check its delivery status."
    )


def general_info_agent(user_message):
    """Handle general customer questions."""

    return (
        "General Info Agent: I can help with general questions "
        "about our services, policies, and customer support."
    )