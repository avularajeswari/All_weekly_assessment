
import secrets


# Store refund requests waiting for approval
pending_approvals = {}


def create_approval_request(order_id, amount):

    request_id = secrets.token_urlsafe(8)

    pending_approvals[request_id] = {
        "order_id": order_id,
        "amount": amount,
        "approved": False,
        "approval_token": None
    }

    return {
        "request_id": request_id,
        "status": "PENDING APPROVAL",
        "order_id": order_id,
        "amount": amount
    }


def approve_refund(request_id):

    request = pending_approvals.get(request_id)

    if not request:
        return {"error": "Invalid approval request"}

    if request["approved"]:
        return {"error": "Request already approved"}

    # Generate a unique approval token
    token = secrets.token_urlsafe(24)

    request["approved"] = True
    request["approval_token"] = token

    return {
        "status": "APPROVED",
        "request_id": request_id,
        "approval_token": token
    }


def verify_approval(request_id, order_id, amount, token):

    request = pending_approvals.get(request_id)

    if not request:
        return False

    if request["approved"] is not True:
        return False

    if request["order_id"] != order_id:
        return False

    if request["amount"] != amount:
        return False

    if not secrets.compare_digest(
        request["approval_token"] or "",
        token or ""
    ):
        return False

    # Make approval one-time use
    del pending_approvals[request_id]

    return True
