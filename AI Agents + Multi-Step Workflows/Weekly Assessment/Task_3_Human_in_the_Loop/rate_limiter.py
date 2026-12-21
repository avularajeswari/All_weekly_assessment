
from collections import defaultdict, deque
from datetime import datetime, timezone, timedelta

MAX_RUNS = 5
TIME_WINDOW = timedelta(hours=1)

# Store timestamps separately for each user
user_runs = defaultdict(deque)


def check_rate_limit(user_id):
    now = datetime.now(timezone.utc)
    cutoff = now - TIME_WINDOW

    # Remove runs older than one hour
    while user_runs[user_id] and user_runs[user_id][0] <= cutoff:
        user_runs[user_id].popleft()

    # Block if the user already used 5 runs
    if len(user_runs[user_id]) >= MAX_RUNS:
        return {
            "allowed": False,
            "status_code": 429,
            "message": "Rate limit exceeded. Maximum 5 runs per hour."
        }

    # Record this run
    user_runs[user_id].append(now)

    return {
        "allowed": True,
        "status_code": 200,
        "message": "Agent run allowed."
    }
