
def issue_refund(order_id: int, amount: float):
    """
    Simulate refund execution after approval.
    No actual money is transferred.
    """

    return {
        "order_id": order_id,
        "amount": amount,
        "status": "APPROVED_SIMULATED",
        "message": "Refund authorized after human approval."
    }
