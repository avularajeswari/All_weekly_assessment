# Task 4 – Router and Multi-Agent Design

## 1. Project Overview

This project implements a router pattern that directs customer requests to one of three specialist agents:

- Refund Agent
- Order Status Agent
- General Info Agent

The orchestrator coordinates the routing and combines results from independent parallel tasks.

## 2. Project Structure

```text
Task_4_Router_and_Multi_Agent/
├── router.py
├── agents.py
├── orchestrator.py
├── requirements.txt
├── README.md
└── tests/
    └── test_router.py
```

## 3. Router Pattern

The router examines the user's message and selects the appropriate specialist agent.

| Request type | Selected agent |
|---|---|
| Refund requests | refund |
| Order tracking and delivery | order-status |
| General questions | general-info |

## 4. Routing Accuracy

Nine test requests were prepared:

| Specialist agent | Test requests |
|---|---:|
| Refund Agent | 3 |
| Order Status Agent | 3 |
| General Info Agent | 3 |
| **Total** | **9** |

Expected routing accuracy: **9/9 = 100%**

## 5. Orchestrator and Sub-Agent Design – 6 Lines

1. The orchestrator receives the user's request.
2. The router identifies the request category.
3. The orchestrator sends the request to the correct specialist sub-agent.
4. Each sub-agent handles its own specific task.
5. Independent sub-agents can execute tasks in parallel, and the orchestrator aggregates their results.
6. This design is worthwhile when a system has multiple specialized tasks, reusable agents, or independent work that can run concurrently.

## 6. Parallel Execution

Two independent tasks run using `asyncio.gather()`:

- Retrieve order information.
- Retrieve refund policy information.

The orchestrator combines both results into one answer.

## 7. Installation and Testing

Run the tests:

```bash
python -m pytest tests -v
```

Expected result:

- 9/9 routing requests classified correctly.
- Orchestrator selects the correct specialist.
- Parallel sub-task results are aggregated.
- All 3 automated tests pass.

## 8. Technologies Used

- Python
- Asyncio
- Pytest

## 9. Concepts Learned

- Router pattern
- Specialist agents
- Orchestrator pattern
- Multi-agent architecture
- Parallel sub-agent execution
- Result aggregation