
from uuid import uuid4
from datetime import datetime, timezone

# Temporary storage for pending actions
pending_actions = {}


def create_pending_action(action_type, action_input, user_id="user1"):
    action_id = str(uuid4())

    action = {
        "id": action_id,
        "user_id": user_id,
        "action_type": action_type,
        "action_input": action_input,
        "status": "PENDING",
        "created_at": datetime.now(timezone.utc).isoformat()
    }

    pending_actions[action_id] = action

    return action


def get_pending_actions():
    return list(pending_actions.values())


def approve_action(action_id):
    action = pending_actions.get(action_id)

    if not action:
        return {"error": "Action not found"}

    if action["status"] != "PENDING":
        return {"error": "Action is not pending"}

    action["status"] = "APPROVED"

    return action


def reject_action(action_id):
    action = pending_actions.get(action_id)

    if not action:
        return {"error": "Action not found"}

    if action["status"] != "PENDING":
        return {"error": "Action is not pending"}

    action["status"] = "REJECTED"

    return action
