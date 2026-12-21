
from agent_loop import run_agent


if __name__ == "__main__":

    print("CUSTOMER REFUND AGENT")

    customer_id = 5
    order_id = 1042

    result = run_agent(customer_id, order_id)

    print("\nFinal Result:")
    print(result)
