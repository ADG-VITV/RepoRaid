import unittest

from bank import Account


class TestAccountOverdraftProtection(unittest.TestCase):
    def test_allows_amount_within_balance(self):
        account = Account("ACC-1", "Alice", 100.0)

        self.assertTrue(account.overdraft_protection(75.0))
        self.assertTrue(account.overdraft_protection(100.0))

    def test_rejects_amount_above_balance(self):
        account = Account("ACC-1", "Alice", 100.0)

        self.assertFalse(account.overdraft_protection(100.01))

    def test_rejects_negative_amount(self):
        account = Account("ACC-1", "Alice", 100.0)

        self.assertFalse(account.overdraft_protection(-1.0))


if __name__ == "__main__":
    unittest.main()
