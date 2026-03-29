import unittest

from bank import Account


class WithdrawTests(unittest.TestCase):
    def test_withdraw_reduces_balance_and_records_transaction(self):
        account = Account("ACC-001", "Alice", 100.0)

        result = account.withdraw(40.0)

        self.assertTrue(result)
        self.assertEqual(account.balance, 60.0)
        self.assertEqual(account.transactions, [("Withdraw", 40.0)])

    def test_withdraw_rejects_insufficient_balance(self):
        account = Account("ACC-001", "Alice", 25.0)

        result = account.withdraw(50.0)

        self.assertFalse(result)
        self.assertEqual(account.balance, 25.0)
        self.assertEqual(account.transactions, [])

    def test_withdraw_rejects_non_positive_amounts(self):
        account = Account("ACC-001", "Alice", 25.0)

        self.assertFalse(account.withdraw(0))
        self.assertFalse(account.withdraw(-5))
        self.assertEqual(account.balance, 25.0)
        self.assertEqual(account.transactions, [])

    def test_withdraw_rejects_non_numeric_amounts(self):
        account = Account("ACC-001", "Alice", 25.0)

        result = account.withdraw("10")

        self.assertFalse(result)
        self.assertEqual(account.balance, 25.0)
        self.assertEqual(account.transactions, [])


if __name__ == "__main__":
    unittest.main()
