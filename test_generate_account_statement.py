from bank import Account, Bank


def test_generate_account_statement_returns_transactions_for_matching_account():
    bank = Bank("Test Bank")
    account = Account("ACC-1", "Alice", 150.0)
    account.transactions.extend([("Deposit", 100), ("Withdraw", 25)])
    bank.accounts.append(account)

    statement = bank.generate_account_statement("ACC-1")

    assert statement == [("Deposit", 100), ("Withdraw", 25)]


def test_generate_account_statement_returns_none_for_unknown_account():
    bank = Bank("Test Bank")
    bank.accounts.append(Account("ACC-1", "Alice", 150.0))

    statement = bank.generate_account_statement("ACC-404")

    assert statement is None


def test_generate_account_statement_returns_copy_of_transaction_history():
    bank = Bank("Test Bank")
    account = Account("ACC-1", "Alice", 150.0)
    account.transactions.append(("Deposit", 50))
    bank.accounts.append(account)

    statement = bank.generate_account_statement("ACC-1")
    statement.append(("Withdraw", 10))

    assert account.transactions == [("Deposit", 50)]


def test_generate_account_statement_supports_empty_transaction_history():
    bank = Bank("Test Bank")
    account = Account("ACC-2", "Bob", 0.0)
    bank.accounts.append(account)

    statement = bank.generate_account_statement("ACC-2")

    assert statement == []
