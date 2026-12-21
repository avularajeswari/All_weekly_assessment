
# Customer Refund Agent – Agent Core and Audit Trail

## Project Overview

This project implements a Customer Refund Agent using Python.

The agent processes customer refund requests by retrieving order details, checking refund eligibility, and requesting human approval before simulating a refund.

It uses a tool registry, an agent loop, human approval enforcement, and JSONL-based audit logging.

## Task 1 Objectives

- Build a tool registry containing five tools.
- Define input schemas and risk levels for each tool.
- Implement an agent loop with a maximum of 8 iterations.
- Implement stopping conditions.
- Add human approval for high-risk refund operations.
- Record agent activities in a JSONL audit log.
- Mask customer email addresses in audit records.
- Print the complete audit trail.

## Project Structure

```text
Task_1_Agent_Core_Audit/
│
├── main.py
├── tool_registry.py
├── agent_loop.py
├── audit_logger.py
├── approval_manager.py
├── test_approval.py
├── test_audit.py
├── README.md
├── requirements.txt
│
├── tools/
│   ├── __init__.py
│   ├── order_tools.py
│   ├── customer_tools.py
│   ├── policy_tools.py
│   ├── email_tools.py
│   └── refund_tools.py
│
└── audit_logs/
    └── audit.jsonl
```

## Tools Implemented

| Tool | Description | Risk Level |
|---|---|---|
| get_order(order_id) | Retrieves order details | LOW |
| get_customer(customer_id) | Retrieves customer details | LOW |
| check_policy(order_id) | Checks refund eligibility | LOW |
| draft_email(customer_id, text) | Creates a customer email draft | MEDIUM |
| issue_refund(order_id, amount) | Requests a refund | HIGH |

## Agent Workflow

The agent processes the following request:

**Customer 5 asks for a refund for order 1042.**

Execution steps:

1. Retrieve order details using `get_order`.
2. Check refund eligibility using `check_policy`.
3. Request a refund using `issue_refund`.
4. Stop and wait for human approval.

### Expected Output

```text
Step 1: get_order(1042)

Step 2: check_policy(1042)
Refund eligible: True

Step 3: issue_refund(1042, 50000)
Status: PENDING APPROVAL
```

## Human Approval Enforcement

Refund operations are classified as HIGH risk.

The agent cannot execute the simulated refund without a valid approval token.

Approval process:

1. Create a refund approval request.
2. Wait for a human decision.
3. Generate an approval token after approval.
4. Verify the token, order ID, and refund amount.
5. Execute the simulated refund after successful verification.

If approval is rejected or invalid, the refund is not executed.

**Note:** This is a local learning simulation. It does not transfer real money and does not provide production-grade approver authentication.

## Audit Logging

All agent steps are stored in:

`audit_logs/audit.jsonl`

Each record contains:

- run_id
- timestamp
- step
- thought
- action
- action_input
- observation
- tokens

Customer email addresses are masked before audit records are written.

## Stopping Conditions

The agent stops when:

- A final answer is received.
- A tool returns a terminal signal.
- A refund requires human approval.
- An error occurs.
- The maximum iteration limit of 8 is reached.

## Installation

### Step 1: Open the project folder

Open a terminal inside `Task_1_Agent_Core_Audit`.

### Step 2: Install requirements

```bash
pip install -r requirements.txt
```

No third-party packages are currently required.

## How to Run

### Run the Customer Refund Agent

```bash
python main.py
```

### Test Human Approval

```bash
python test_approval.py
```

Enter `yes` to approve or `no` to reject.

### Test Email Masking and Audit Logging

```bash
python test_audit.py
```

## Technologies Used

- Python
- JSON
- JSONL
- Regular Expressions
- UUID
- Datetime
- Human-in-the-loop approval

## Learning Outcomes

- Understanding tool registries.
- Building an agent execution loop.
- Implementing risk-based tool execution.
- Enforcing human approval.
- Creating structured audit logs.
- Masking sensitive customer information.

## Project Status

Task 1 – Agent Core and Audit Trail: Implemented and tested.
