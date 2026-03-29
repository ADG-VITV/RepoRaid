from bank import BankEmployee


def test_suspend_account_returns_expected_message_for_numeric_account():
    employee = BankEmployee("EMP-1", "Alice", "Manager")

    assert employee.suspend_account(12345) == "Account 12345 suspended"


def test_suspend_account_returns_expected_message_for_string_account():
    employee = BankEmployee("EMP-2", "Bob", "Clerk")

    assert employee.suspend_account("ACC-001") == "Account ACC-001 suspended"
