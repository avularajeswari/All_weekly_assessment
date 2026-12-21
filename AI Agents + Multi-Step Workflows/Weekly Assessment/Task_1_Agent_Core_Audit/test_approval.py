
from tool_registry import execute_tool
from approval_manager import approve_refund


order_id = 1042
amount = 50000

print("\n1. Agent requests refund")

result = execute_tool(
    "issue_refund",
    {
        "order_id": order_id,
        "amount": amount
    }
)

print(result)

request_id = result["request_id"]

print("\n2. Human reviews refund")

decision = input("Approve this refund? (yes/no): ")

if decision.lower() == "yes":

    approval = approve_refund(request_id)

    print("\nHuman approval result:")
    print({
        "status": approval["status"],
        "request_id": approval["request_id"]
    })

    print("\n3. Agent verifies approval")

    final_result = execute_tool(
        "issue_refund",
        {
            "order_id": order_id,
            "amount": amount
        },
        request_id=request_id,
        approval_token=approval["approval_token"]
    )

    print("\nFinal Result:")
    print(final_result)

else:
    print("\nRefund rejected by human.")
