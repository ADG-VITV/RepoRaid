from bank import BankEmployee


def test_view_account_details_returns_numeric_account_number():
    employee = BankEmployee("EMP-1", "Alice", "Manager")

    assert employee.view_account_details(12345) == 12345


def test_view_account_details_returns_string_account_number():
    employee = BankEmployee("EMP-2", "Bob", "Clerk")

    assert employee.view_account_details("ACC-001") == "ACC-001"


def test_view_account_details_preserves_none_values():
    employee = BankEmployee("EMP-3", "Charlie", "Support")

    assert employee.view_account_details(None) is None


def test_view_account_details_preserves_complex_identifiers():
    employee = BankEmployee("EMP-4", "Dana", "Auditor")
    account_number = {"account": "ACC-9"}

    assert employee.view_account_details(account_number) is account_number
