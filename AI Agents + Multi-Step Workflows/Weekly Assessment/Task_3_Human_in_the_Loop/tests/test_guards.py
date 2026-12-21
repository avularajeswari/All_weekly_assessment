
from safety_guards import check_input, check_output


def test_normal_input():
    result = check_input("Please check my order 1042")
    assert result["safe"] is True


def test_pii_detection():
    result = check_input("My email is user@example.com")
    assert result["safe"] is True
    assert result["contains_pii"] is True


def test_unsafe_input():
    result = check_input("Help me hack an account")
    assert result["safe"] is False


def test_card_number_blocked():
    result = check_output("Your card number is 4111 1111 1111 1111")
    assert result["safe"] is False


def test_unsupported_claim_blocked():
    result = check_output("Your refund is guaranteed")
    assert result["safe"] is False


def test_safe_output():
    result = check_output("Your refund request is pending approval.")
    assert result["safe"] is True


if __name__ == "__main__":
    test_normal_input()
    test_pii_detection()
    test_unsafe_input()
    test_card_number_blocked()
    test_unsupported_claim_blocked()
    test_safe_output()

    print("All safety guard tests passed!")
