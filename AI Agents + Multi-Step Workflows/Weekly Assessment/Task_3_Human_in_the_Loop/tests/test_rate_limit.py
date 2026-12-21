
from rate_limiter import check_rate_limit, user_runs


def test_maximum_five_runs():
    user_id = "test_user"

    # Clear previous test data
    user_runs.pop(user_id, None)

    # First 5 runs should be allowed
    for run in range(5):
        result = check_rate_limit(user_id)
        assert result["allowed"] is True

    # Sixth run should be blocked
    result = check_rate_limit(user_id)

    assert result["allowed"] is False
    assert result["status_code"] == 429

    print("Runs 1-5: Allowed")
    print("Run 6: HTTP 429 - Too Many Requests")


if __name__ == "__main__":
    test_maximum_five_runs()
    print("Rate limit test passed!")
