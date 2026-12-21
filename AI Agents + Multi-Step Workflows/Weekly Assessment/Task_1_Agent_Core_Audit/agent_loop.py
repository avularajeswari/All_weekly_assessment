
from tool_registry import execute_tool
from audit_logger import AuditLogger

MAX_ITERATIONS = 8


def run_agent(customer_id, order_id):

    print("\nCustomer Refund Agent Started")
    print("=" * 40)

    logger = AuditLogger()

    step = 0
    final_result = {}

    while step < MAX_ITERATIONS:

        step += 1

        # Step 1: Get order details
        if step == 1:
            action = "get_order"
            action_input = {"order_id": order_id}
            thought = "Retrieve order details."

        # Step 2: Check refund policy
        elif step == 2:
            action = "check_policy"
            action_input = {"order_id": order_id}
            thought = "Check whether the order is eligible for a refund."

        # Step 3: Request refund
        elif step == 3:
            action = "issue_refund"
            action_input = {
                "order_id": order_id,
                "amount": order_details["amount"]
            }
            thought = "Request refund. Human approval is required."

        else:
            break

        print(f"\nStep {step}: {action}")
        print(f"Input: {action_input}")

        # Execute the selected tool
        observation = execute_tool(action, action_input)

        print(f"Observation: {observation}")

        # Record every executed step
        logger.log_step(
            step=step,
            thought=thought,
            action=action,
            action_input=action_input,
            observation=observation,
            tokens=0
        )

        # Stop if a tool returns an error
        if not isinstance(observation, dict):
            print("Invalid tool response. Agent stopped.")
            break

        if "error" in observation:
            print("Agent stopped due to an error.")
            final_result = observation
            break

        # Save order details for the refund amount
        if action == "get_order":
            order_details = observation

        # Check refund eligibility
        elif action == "check_policy":

            if not observation.get("eligible", False):
                print("Refund not eligible. Agent stopped.")
                final_result = observation
                break

        # Handle refund response
        elif action == "issue_refund":

            final_result = observation

            if observation.get("status") == "PENDING APPROVAL":
                print("\nRefund requires human approval.")
                break

            # Stop on a successful terminal refund result
            if observation.get("status") == "APPROVED_SIMULATED":
                print("\nRefund completed in simulation.")
                break

        # Stop on an explicit terminal signal
        if observation.get("terminal") is True:
            print("Terminal tool signal received. Agent stopped.")
            break

        # Stop if a tool returns a final answer
        if observation.get("final_answer"):
            print("Final answer received. Agent stopped.")
            break

    else:
        print("\nMaximum iteration limit reached.")

    print("\nAgent Execution Completed")
    print("=" * 40)
    print(f"Run ID: {logger.run_id}")
    # Print complete audit trail
    logger.print_audit_trail()
    return final_result
