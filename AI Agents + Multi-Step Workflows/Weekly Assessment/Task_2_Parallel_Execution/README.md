
# Task 2 – Parallel Execution and Error Recovery

## Project Overview

This project demonstrates parallel tool execution and error recovery using Python asyncio.

The Customer Refund Agent executes order lookup, customer lookup, and refund policy checking concurrently.

It also compares sequential and parallel execution times and handles random tool failures using bounded retries.

## Requirements

- Convert lookup tools into asynchronous functions.
- Execute get_order, get_customer, and check_policy in parallel.
- Compare sequential and parallel execution time.
- Simulate random tool failures.
- Return errors as observations.
- Retry failed tools with a maximum of 2 retries.
- Run the agent 3 times without crashing.

## Project Structure

```text
Task_2_Parallel_Execution/
│
├── async_tools.py
├── main.py
├── README.md
└── requirements.txt
```

## Tools

| Tool | Description |
|---|---|
| get_order(order_id) | Retrieves order information |
| get_customer(customer_id) | Retrieves customer information |
| check_policy(order_id) | Checks refund eligibility |

All three lookup tools are asynchronous Python functions.

## Parallel Execution

The project uses:

`asyncio.gather()`

This allows the three lookup tools to run concurrently instead of waiting for each tool sequentially.

## Execution Time Comparison

Example measured output:

| Execution Type | Time |
|---|---:|
| Sequential | 3.25 seconds |
| Parallel | 1.08 seconds |
| Time Saved | 2.18 seconds |

Parallel execution reduced execution time by approximately 67.1% in this test.

## Error Recovery

The project randomly selects one lookup tool to fail with a simulated timeout.

The agent:

1. Receives the tool error.
2. Records the error as an observation.
3. Retries the failed tool.
4. Returns the result if the retry succeeds.
5. Returns an error observation if all attempts fail.

Maximum retries: 2.

## How to Run

Run the following command:

```bash
python main.py
```

## Technologies Used

- Python
- asyncio
- asyncio.gather()
- time
- random
- Exception Handling

## Learning Outcomes

- Understanding asynchronous programming.
- Executing multiple tools concurrently.
- Measuring performance improvements.
- Handling tool failures.
- Implementing bounded retries.
- Preventing agent crashes.

## Project Status

Task 2 – Parallel Execution and Error Recovery: Implemented and tested.
