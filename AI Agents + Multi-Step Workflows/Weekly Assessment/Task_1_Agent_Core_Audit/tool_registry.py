
# Import all five tools

from tools.order_tools import get_order
from tools.customer_tools import get_customer
from tools.policy_tools import check_policy
from tools.email_tools import draft_email
from tools.refund_tools import issue_refund

# Import approval functions

from approval_manager import (
    create_approval_request,
    verify_approval
)


# =====================================
# TOOL REGISTRY
# =====================================

TOOL_REGISTRY = {

    "get_order": {
        "function": get_order,
        "schema": {
            "order_id": "integer"
        },
        "risk_level": "LOW"
    },

    "get_customer": {
        "function": get_customer,
        "schema": {
            "customer_id": "integer"
        },
        "risk_level": "LOW"
    },

    "check_policy": {
        "function": check_policy,
        "schema": {
            "order_id": "integer"
        },
        "risk_level": "LOW"
    },

    "draft_email": {
        "function": draft_email,
        "schema": {
            "customer_id": "integer",
            "text": "string"
        },
        "risk_level": "MEDIUM"
    },

    "issue_refund": {
        "function": issue_refund,
        "schema": {
            "order_id": "integer",
            "amount": "number"
        },
        "risk_level": "HIGH",
        "requires_approval": True
    }
}


# =====================================
# INPUT VALIDATION
# =====================================

def validate_input(tool_name, tool_input):

    tool = TOOL_REGISTRY[tool_name]
    schema = tool["schema"]

    if not isinstance(tool_input, dict):
        return False, "Tool input must be a dictionary"

    # Check required parameters
    if set(tool_input.keys()) != set(schema.keys()):
        return False, "Invalid or missing input parameters"

    for key, expected_type in schema.items():

        value = tool_input[key]

        if expected_type == "integer":
            if type(value) is not int:
                return False, f"{key} must be an integer"

        elif expected_type == "number":
            if type(value) not in (int, float):
                return False, f"{key} must be a number"

            if value <= 0:
                return False, f"{key} must be positive"

        elif expected_type == "string":
            if not isinstance(value, str) or not value.strip():
                return False, f"{key} must be a non-empty string"

    return True, "Input validated"


# =====================================
# EXECUTE TOOL
# =====================================

def execute_tool(
    tool_name,
    tool_input,
    request_id=None,
    approval_token=None
):

    # Check whether tool exists
    if tool_name not in TOOL_REGISTRY:
        return {
            "error": f"Tool not found: {tool_name}"
        }

    tool = TOOL_REGISTRY[tool_name]

    # Validate input
    valid, message = validate_input(
        tool_name,
        tool_input
    )

    if not valid:
        return {
            "error": message
        }

    # =================================
    # HUMAN APPROVAL ENFORCEMENT
    # =================================

    if tool.get("requires_approval", False):

        order_id = tool_input["order_id"]
        amount = tool_input["amount"]

        # No approval credentials provided
        if request_id is None or approval_token is None:

            return create_approval_request(
                order_id,
                amount
            )

        # Verify approval credentials
        approved = verify_approval(
            request_id,
            order_id,
            amount,
            approval_token
        )

        if not approved:
            return {
                "status": "REJECTED",
                "message": "Invalid, expired or already-used approval."
            }

    # =================================
    # EXECUTE TOOL
    # =================================

    try:

        result = tool["function"](**tool_input)

        return result

    except Exception as error:

        return {
            "error": str(error)
        }
