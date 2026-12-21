
# Customer details tool

def get_customer(customer_id: int):
    """
    Retrieve customer information using customer_id.
    """

    customers = {
        5: {
            "customer_id": 5,
            "name": "Rahul",
            "email": "rahul@example.com"
        }
    }

    customer = customers.get(customer_id)

    if customer:
        return customer

    return {"error": "Customer not found"}
