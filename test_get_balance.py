from bank import Account


def test_get_balance_returns_initial_balance():
    account = Account("ACC-1", "Alice", 125.5)

    assert account.get_balance() == 125.5


def test_get_balance_reflects_positive_and_negative_updates():
    account = Account("ACC-2", "Bob", 200.0)
    account.balance += 25.0
    account.balance -= 10.0

    assert account.get_balance() == 215.0


def test_get_balance_handles_zero_balance():
    account = Account("ACC-3", "Charlie")

    assert account.get_balance() == 0.0


def test_get_balance_supports_negative_balance_values():
    account = Account("ACC-4", "Dana", -15.75)

    assert account.get_balance() == -15.75
