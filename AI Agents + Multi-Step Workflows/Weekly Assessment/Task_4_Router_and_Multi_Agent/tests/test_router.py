import asyncio

from router import classify_request
from orchestrator import handle_request, run_parallel_subtasks


# Nine requests: three for each specialist agent
TEST_REQUESTS = [
    # Refund agent: 3 requests
    ("I want a refund for my order", "refund"),
    ("Please give my money back", "refund"),
    ("I want to return my order", "refund"),

    # Order-status agent: 3 requests
    ("Where is my order?", "order-status"),
    ("Please track my order", "order-status"),
    ("What is my delivery status?", "order-status"),

    # General-info agent: 3 requests
    ("What are your customer support hours?", "general-info"),
    ("Tell me about your services", "general-info"),
    ("How can I contact customer support?", "general-info"),
]


def test_nine_routing_requests():
    correct = 0

    for message, expected_agent in TEST_REQUESTS:
        actual_agent = classify_request(message)

        print(
            f"Request: {message} | "
            f"Expected: {expected_agent} | "
            f"Actual: {actual_agent}"
        )

        if actual_agent == expected_agent:
            correct += 1

    accuracy = (correct / len(TEST_REQUESTS)) * 100

    print(f"\nRouting accuracy: {correct}/9 ({accuracy:.0f}%)")

    assert correct == 9


def test_orchestrator_selects_specialist():
    result = handle_request("Please refund my order")

    assert result["selected_agent"] == "refund"
    assert "Refund Agent" in result["response"]


def test_parallel_subtasks_and_aggregation():
    result = asyncio.run(run_parallel_subtasks())

    assert "Order information" in result
    assert "Refund policy" in result
    assert "Combined Agent Report" in result


if __name__ == "__main__":
    test_nine_routing_requests()
    test_orchestrator_selects_specialist()
    test_parallel_subtasks_and_aggregation()

    print("\nAll Task 4 tests passed!")