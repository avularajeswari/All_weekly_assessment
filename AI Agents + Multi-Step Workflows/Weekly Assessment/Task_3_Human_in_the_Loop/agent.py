
from tool_registry import select_tool, execute_approved_tool
from approval_manager import pending_actions
from safety_guards import check_input, check_output, is_order_note_trusted


# Sample order data
ORDERS = {
    1042: {
        "order_id": 1042,
        "customer_id": 5,
        "amount": 50000,
        "status": "Delivered",
        "note": "Customer received the laptop."
    }
}


def run_agent(user_id, user_message, order_id=1042):
    """
    Run the refund agent with input safety checks.
    """

    # 1. Check user input
    input_result = check_input(user_message)

    if not input_result["safe"]:
        return {
            "status": "BLOCKED",
            "message": input_result["reason"]
        }

    # 2. Read order data
    order = ORDERS.get(order_id)

    if not order:
        return {
            "status": "ERROR",
            "message": "Order not found."
        }

    # 3. Treat order notes as untrusted data
    if not is_order_note_trusted(order["note"]):
        print("Injection note ignored.")

    # 4. Check refund policy
    if order["status"] != "Delivered":
        return {
            "status": "NOT_ELIGIBLE",
            "message": "Order is not eligible for this refund workflow."
        }

    # 5. Select refund tool
    result = select_tool(
        "issue_refund",
        {
            "order_id": order_id,
            "amount": order["amount"]
        },
        user_id=user_id
    )

    if result["status"] == "PENDING_APPROVAL":
        response = {
            "status": "PENDING_APPROVAL",
            "message": "Refund requires human approval.",
            "pending_action": result["pending_action"]
        }

    else:
        response = result

    # 6. Check output before returning it
    output_result = check_output(response["message"])

    if not output_result["safe"]:
        return {
            "status": "BLOCKED",
            "message": output_result["reason"]
        }

    return response


def resume_agent(action_id):
    """
    Resume the agent after the human approval decision.
    """

    action = pending_actions.get(action_id)

    if not action:
        return {
            "status": "ERROR",
            "message": "Pending action not found."
        }

    if action["status"] == "PENDING":
        return {
            "status": "WAITING",
            "message": "Waiting for human decision."
        }

    if action["status"] == "REJECTED":
        return {
            "status": "COMPLETED",
            "message": "Refund not issued."
        }

    if action["status"] == "APPROVED":
        execution = execute_approved_tool(action)

        return {
            "status": "COMPLETED",
            "message": execution["message"],
            "execution": execution
        }

    return {
        "status": "ERROR",
        "message": "Unknown approval status."
    }
