import unittest

from bank import Account


class AccountOverdraftProtectionTest(unittest.TestCase):
    def test_allows_withdrawal_within_balance(self):
        account = Account("001", "Ada", 100.0)

        self.assertTrue(account.overdraft_protection(75.0))
        self.assertEqual(account.balance, 25.0)
        self.assertEqual(account.overdraft_used, 0.0)
        self.assertEqual(account.transactions, [("Withdrawal", 75.0)])

    def test_allows_withdrawal_within_overdraft_limit(self):
        account = Account("001", "Ada", 100.0)

        self.assertTrue(account.overdraft_protection(350.0))
        self.assertEqual(account.balance, -250.0)
        self.assertEqual(account.overdraft_used, 250.0)
        self.assertEqual(account.transactions, [("Overdraft Withdrawal", 350.0)])

    def test_rejects_withdrawal_beyond_overdraft_limit(self):
        account = Account("001", "Ada", 100.0)

        self.assertFalse(account.overdraft_protection(700.0))
        self.assertEqual(account.balance, 100.0)
        self.assertEqual(account.overdraft_used, 0.0)
        self.assertEqual(account.transactions, [])

    def test_rejects_invalid_amounts(self):
        account = Account("001", "Ada", 100.0)

        self.assertFalse(account.overdraft_protection(0))
        self.assertFalse(account.overdraft_protection(-1))
        self.assertFalse(account.overdraft_protection("100"))
        self.assertEqual(account.balance, 100.0)
        self.assertEqual(account.transactions, [])


if __name__ == "__main__":
    unittest.main()
