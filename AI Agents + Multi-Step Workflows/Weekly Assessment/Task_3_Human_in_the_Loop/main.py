
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from agent import run_agent, resume_agent
from approval_manager import (
    get_pending_actions,
    approve_action,
    reject_action
)
from rate_limiter import check_rate_limit


app = FastAPI(
    title="Human-in-the-Loop Refund Agent",
    description="Refund agent with approval and safety guards",
    version="1.0"
)


# Request model
class AgentRequest(BaseModel):
    user_id: str
    message: str
    order_id: int = 1042


# Start an agent run
@app.post("/run")
def start_agent(request: AgentRequest):

    # Check rate limit
    limit_result = check_rate_limit(request.user_id)

    if not limit_result["allowed"]:
        raise HTTPException(
            status_code=429,
            detail=limit_result["message"]
        )

    # Run the agent
    result = run_agent(
        user_id=request.user_id,
        user_message=request.message,
        order_id=request.order_id
    )

    return result


# View all pending actions
@app.get("/pending-actions")
def view_pending_actions():
    return get_pending_actions()


# Approve a pending action
@app.post("/pending-actions/{action_id}/approve")
def approve_pending_action(action_id: str):

    result = approve_action(action_id)

    if "error" in result:
        raise HTTPException(
            status_code=404,
            detail=result["error"]
        )

    # Resume the agent after approval
    return resume_agent(action_id)


# Reject a pending action
@app.post("/pending-actions/{action_id}/reject")
def reject_pending_action(action_id: str):

    result = reject_action(action_id)

    if "error" in result:
        raise HTTPException(
            status_code=404,
            detail=result["error"]
        )

    # Resume the agent after rejection
    return resume_agent(action_id)


@app.get("/")
def home():
    return {
        "message": "Human-in-the-Loop Refund Agent is running!"
    }
