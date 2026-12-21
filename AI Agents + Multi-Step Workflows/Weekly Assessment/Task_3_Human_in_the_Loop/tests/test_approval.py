
from tool_registry import (
    select_tool,
    execute_approved_tool,
    notifications
)

from approval_manager import (
    approve_action,
    reject_action
)


def test_read_tool():
    result = select_tool(
        "get_order",
        {"order_id": 1042}
    )

    assert result["status"] == "READY"


def test_refund_requires_approval():
    result = select_tool(
        "issue_refund",
        {"order_id": 1042, "amount": 50000}
    )

    assert result["status"] == "PENDING_APPROVAL"

    action_id = result["pending_action"]["id"]

    # Refund cannot execute before approval
    blocked = execute_approved_tool(result["pending_action"])
    assert blocked["status"] == "BLOCKED"

    # Human approves
    approved_action = approve_action(action_id)
    assert approved_action["status"] == "APPROVED"

    # Execute after approval
    execution = execute_approved_tool(approved_action)

    assert execution["status"] == "REFUND_EXECUTED_SIMULATED"


def test_rejected_refund():
    result = select_tool(
        "issue_refund",
        {"order_id": 1042, "amount": 50000}
    )

    action_id = result["pending_action"]["id"]

    rejected_action = reject_action(action_id)

    assert rejected_action["status"] == "REJECTED"

    execution = execute_approved_tool(rejected_action)

    assert execution["status"] == "BLOCKED"


def test_write_tool_notification():
    result = select_tool(
        "save_note",
        {"note": "Customer requested refund update"},
        user_id="user1"
    )

    assert result["status"] == "EXECUTED"
    assert result["risk"] == "WRITE"
    assert result["notification"]["user_id"] == "user1"
    assert len(notifications) > 0

    print("WRITE tool executed.")
    print("Notification recorded.")


if __name__ == "__main__":
    test_read_tool()
    test_refund_requires_approval()
    test_rejected_refund()
    test_write_tool_notification()

    print("All approval tests passed!")
