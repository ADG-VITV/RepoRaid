from bank import Account, Bank


def test_calculate_total_assets_sums_all_account_balances():
    bank = Bank("Test Bank")
    bank.accounts.extend(
        [
            Account("ACC-1", "Alice", 100.0),
            Account("ACC-2", "Bob", 250.5),
            Account("ACC-3", "Charlie", 49.5),
        ]
    )

    assert bank.calculate_total_assets() == 400.0


def test_calculate_total_assets_returns_zero_for_no_accounts():
    bank = Bank("Test Bank")

    assert bank.calculate_total_assets() == 0


def test_calculate_total_assets_handles_negative_balances():
    bank = Bank("Test Bank")
    bank.accounts.extend(
        [
            Account("ACC-1", "Alice", 100.0),
            Account("ACC-2", "Bob", -25.0),
        ]
    )

    assert bank.calculate_total_assets() == 75.0


def test_calculate_total_assets_reflects_runtime_balance_changes():
    bank = Bank("Test Bank")
    account = Account("ACC-9", "Dana", 10.0)
    bank.accounts.append(account)
    account.balance += 15.0

    assert bank.calculate_total_assets() == 25.0
