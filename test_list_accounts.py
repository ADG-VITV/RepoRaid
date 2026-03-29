from bank import Account, Bank


def test_list_accounts_returns_all_account_details():
    bank = Bank("Test Bank")
    bank.accounts.extend(
        [
            Account("ACC-1", "Alice", 100.0),
            Account("ACC-2", "Bob", 250.5),
        ]
    )

    assert bank.list_accounts() == [
        {"account_number": "ACC-1", "account_holder": "Alice", "balance": 100.0},
        {"account_number": "ACC-2", "account_holder": "Bob", "balance": 250.5},
    ]


def test_list_accounts_returns_empty_list_when_no_accounts_exist():
    bank = Bank("Test Bank")

    assert bank.list_accounts() == []


def test_list_accounts_reflects_runtime_balance_changes():
    bank = Bank("Test Bank")
    account = Account("ACC-9", "Dana", 10.0)
    bank.accounts.append(account)
    account.balance = 42.0

    assert bank.list_accounts() == [
        {"account_number": "ACC-9", "account_holder": "Dana", "balance": 42.0}
    ]


def test_list_accounts_returns_new_list_instances():
    bank = Bank("Test Bank")
    bank.accounts.append(Account("ACC-1", "Alice", 100.0))

    listed = bank.list_accounts()
    listed.append({"account_number": "ACC-X", "account_holder": "Mallory", "balance": 0.0})

    assert len(bank.accounts) == 1
