
# Customer email drafting tool

def draft_email(customer_id: int, text: str):
    """
    Draft a refund email for the customer.
    """

    return {
        "customer_id": customer_id,
        "email_draft": text,
        "status": "Draft created"
    }
