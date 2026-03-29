from bank import Account, Bank, Loan


def test_process_loan_payments_deducts_installment_and_reduces_remaining_balance():
    bank = Bank("Test Bank")
    account = Account("ACC-1", "Alice", 200.0)
    loan = Loan("LOAN-1", "ACC-1", 120.0, 5.0, 12)
    bank.accounts.append(account)
    bank.loans.append(loan)

    bank.process_loan_payments()

    assert account.balance == 190.0
    assert loan.remaining_balance == 110.0


def test_process_loan_payments_skips_accounts_with_insufficient_balance():
    bank = Bank("Test Bank")
    account = Account("ACC-2", "Bob", 5.0)
    loan = Loan("LOAN-2", "ACC-2", 120.0, 5.0, 12)
    bank.accounts.append(account)
    bank.loans.append(loan)

    bank.process_loan_payments()

    assert account.balance == 5.0
    assert loan.remaining_balance == 120.0


def test_process_loan_payments_skips_loans_with_non_positive_tenure():
    bank = Bank("Test Bank")
    account = Account("ACC-3", "Charlie", 100.0)
    loan = Loan("LOAN-3", "ACC-3", 100.0, 5.0, 0)
    bank.accounts.append(account)
    bank.loans.append(loan)

    bank.process_loan_payments()

    assert account.balance == 100.0
    assert loan.remaining_balance == 100.0
