
from approval_manager import create_pending_action

TOOL_REGISTRY = {
    "get_order": {
        "risk": "READ",
        "requires_approval": False
    },
    "get_customer": {
        "risk": "READ",
        "requires_approval": False
    },
    "check_policy": {
        "risk": "READ",
        "requires_approval": False
    },
    "draft_email": {
        "risk": "WRITE",
        "requires_approval": False
    },
    "save_note": {
        "risk": "WRITE",
        "requires_approval": False
    },
    "issue_refund": {
        "risk": "DELETE",
        "requires_approval": True
    },
    "send_email": {
        "risk": "SEND",
        "requires_approval": True
    }
}

# Store WRITE notifications
notifications = []


def select_tool(tool_name, tool_input, user_id="user1"):
    tool = TOOL_REGISTRY.get(tool_name)

    if not tool:
        return {
            "status": "ERROR",
            "message": f"Unknown tool: {tool_name}"
        }

    risk = tool["risk"]

    # DELETE and SEND always require approval
    if tool["requires_approval"]:
        action = create_pending_action(
            action_type=tool_name,
            action_input=tool_input,
            user_id=user_id
        )

        return {
            "status": "PENDING_APPROVAL",
            "message": "Human approval is required.",
            "pending_action": action
        }

    # WRITE tools execute and notify
    if risk == "WRITE":
        result = execute_write_tool(tool_name, tool_input)

        notification = {
            "user_id": user_id,
            "tool": tool_name,
            "message": f"WRITE action completed: {tool_name}"
        }

        notifications.append(notification)

        return {
            "status": "EXECUTED",
            "risk": risk,
            "result": result,
            "notification": notification,
            "message": "WRITE action completed and notification recorded."
        }

    # READ tools are allowed automatically
    return {
        "status": "READY",
        "risk": risk,
        "message": f"{tool_name} is allowed to execute."
    }


def execute_write_tool(tool_name, tool_input):
    """Simulate a WRITE operation."""

    if tool_name == "draft_email":
        return {
            "status": "DRAFT_CREATED",
            "customer_id": tool_input.get("customer_id"),
            "text": tool_input.get("text")
        }

    if tool_name == "save_note":
        return {
            "status": "NOTE_SAVED_SIMULATED",
            "note": tool_input.get("note")
        }

    return {
        "status": "ERROR",
        "message": "Unsupported WRITE tool."
    }


def execute_approved_tool(action):
    """Execute DELETE/SEND actions only after approval."""

    if action["status"] != "APPROVED":
        return {
            "status": "BLOCKED",
            "message": "Human approval is required before execution."
        }

    if action["action_type"] == "issue_refund":
        order_id = action["action_input"].get("order_id")
        amount = action["action_input"].get("amount")

        return {
            "status": "REFUND_EXECUTED_SIMULATED",
            "order_id": order_id,
            "amount": amount,
            "message": "Refund executed after human approval."
        }

    if action["action_type"] == "send_email":
        return {
            "status": "EMAIL_SENT_SIMULATED",
            "message": "Email sent after human approval."
        }

    return {
        "status": "ERROR",
        "message": "Unsupported action."
    }
