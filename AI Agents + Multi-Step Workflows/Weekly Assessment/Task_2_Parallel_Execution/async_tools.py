
import asyncio


# Simulate each tool taking 1 second
async def get_order(order_id):
    await asyncio.sleep(1)

    return {
        "order_id": order_id,
        "customer_id": 5,
        "product": "Laptop",
        "amount": 50000,
        "status": "Delivered"
    }


async def get_customer(customer_id):
    await asyncio.sleep(1)

    return {
        "customer_id": customer_id,
        "name": "Rahul",
        "email": "rahul@example.com"
    }


async def check_policy(order_id):
    await asyncio.sleep(1)

    return {
        "order_id": order_id,
        "eligible": True,
        "message": "Order is eligible for refund"
    }
