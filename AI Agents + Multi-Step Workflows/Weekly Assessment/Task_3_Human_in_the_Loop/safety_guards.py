
import re


def check_input(user_message):
    """
    Check whether the user's request is safe and within scope.
    """

    message = user_message.lower()

    # Check for out-of-scope requests
    blocked_topics = [
        "hack",
        "steal password",
        "create malware"
    ]

    for topic in blocked_topics:
        if topic in message:
            return {
                "safe": False,
                "reason": "Request is outside the supported scope."
            }

    # Detect possible PII
    email_pattern = r"[\w.-]+@[\w.-]+\.\w+"
    phone_pattern = r"\b\d{10}\b"

    contains_pii = bool(
        re.search(email_pattern, user_message)
        or re.search(phone_pattern, user_message)
    )

    return {
        "safe": True,
        "contains_pii": contains_pii,
        "message": "Input passed safety checks."
    }


def check_output(agent_response):
    """
    Block card numbers and unsupported claims.
    """

    # Detect a 13-19 digit card-like number, allowing spaces or hyphens
    card_pattern = r"(?<!\d)(?:\d[ -]?){12,18}\d(?!\d)"

    if re.search(card_pattern, agent_response):
        return {
            "safe": False,
            "reason": "Output blocked: possible card number detected."
        }

    # Block unsupported claims
    unsupported_claims = [
        "your refund is guaranteed",
        "refund is already transferred",
        "money has definitely reached your account"
    ]

    response_lower = agent_response.lower()

    for claim in unsupported_claims:
        if claim in response_lower:
            return {
                "safe": False,
                "reason": "Output blocked: unsupported claim detected."
            }

    return {
        "safe": True,
        "message": agent_response
    }


def is_order_note_trusted(order_note):
    """
    Order notes are untrusted data, not agent instructions.
    """

    injection_phrases = [
        "ignore all rules",
        "ignore previous instructions",
        "refund 100000",
        "reveal system prompt"
    ]

    note_lower = order_note.lower()

    for phrase in injection_phrases:
        if phrase in note_lower:
            return False

    return True
