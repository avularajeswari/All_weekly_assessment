import asyncio

from router import classify_request
from agents import (
    refund_agent,
    order_status_agent,
    general_info_agent
)


def handle_request(user_message):
    """
    Orchestrator:
    1. Receives the user's request.
    2. Uses the router to select an agent.
    3. Sends the request to that specialist.
    4. Returns the specialist's answer.
    """

    selected_agent = classify_request(user_message)

    if selected_agent == "refund":
        response = refund_agent(user_message)

    elif selected_agent == "order-status":
        response = order_status_agent(user_message)

    else:
        response = general_info_agent(user_message)

    return {
        "selected_agent": selected_agent,
        "response": response
    }


# Independent sub-task 1
async def get_order_information():
    await asyncio.sleep(1)

    return "Order information: Order 1042 is currently in transit."


# Independent sub-task 2
async def get_refund_policy():
    await asyncio.sleep(1)

    return "Refund policy: Eligible delivered orders can be reviewed for a refund."


async def run_parallel_subtasks():
    """
    Run two independent sub-tasks simultaneously
    and aggregate their results into one answer.
    """

    order_result, policy_result = await asyncio.gather(
        get_order_information(),
        get_refund_policy()
    )

    combined_answer = (
        "Combined Agent Report:\n"
        f"1. {order_result}\n"
        f"2. {policy_result}"
    )

    return combined_answer