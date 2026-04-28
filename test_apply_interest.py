from bank import Account


def test_apply_interest_increases_balance_and_records_transaction():
    account = Account("A-1", "Ada Lovelace", 100.0)

    assert account.apply_interest(0.05) is True
    assert account.balance == 105.0
    assert account.transactions[-1] == ("Interest Applied", 5.0)


def test_apply_interest_handles_zero_balance_and_zero_rate():
    empty_account = Account("A-2", "Grace Hopper", 0.0)
    funded_account = Account("A-3", "Katherine Johnson", 250.0)

    assert empty_account.apply_interest(0.05) is True
    assert empty_account.balance == 0.0
    assert empty_account.transactions[-1] == ("Interest Applied", 0.0)

    assert funded_account.apply_interest(0) is True
    assert funded_account.balance == 250.0
    assert funded_account.transactions[-1] == ("Interest Applied", 0.0)


def test_apply_interest_rejects_invalid_rates():
    account = Account("A-4", "Dorothy Vaughan", 100.0)

    assert account.apply_interest(-0.01) is False
    assert account.apply_interest("0.05") is False
    assert account.balance == 100.0
    assert account.transactions == []
