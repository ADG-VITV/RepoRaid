from bank import Account, Bank


def test_close_account_removes_matching_account():
    bank = Bank("Test Bank")
    first = Account("ACC-1", "Alice", 100.0)
    second = Account("ACC-2", "Bob", 200.0)
    bank.accounts.extend([first, second])

    result = bank.close_account("ACC-1")

    assert result is True
    assert bank.accounts == [second]


def test_close_account_returns_false_when_account_missing():
    bank = Bank("Test Bank")
    bank.accounts.append(Account("ACC-1", "Alice", 100.0))

    result = bank.close_account("ACC-404")

    assert result is False
    assert len(bank.accounts) == 1


def test_close_account_handles_empty_account_list():
    bank = Bank("Test Bank")

    assert bank.close_account("ACC-1") is False


def test_close_account_only_removes_first_matching_account():
    bank = Bank("Test Bank")
    first = Account("ACC-1", "Alice", 100.0)
    duplicate = Account("ACC-1", "Bob", 50.0)
    bank.accounts.extend([first, duplicate])

    result = bank.close_account("ACC-1")

    assert result is True
    assert bank.accounts == [duplicate]
