import unittest

from bank import Account


class OverdraftProtectionTest(unittest.TestCase):
    def test_allows_withdrawal_within_balance(self):
        account = Account("ACC-1", "Ada Lovelace", 100.0)

        self.assertTrue(account.overdraft_protection(100.0))
        self.assertTrue(account.overdraft_protection(25.5))

    def test_rejects_withdrawal_above_balance(self):
        account = Account("ACC-2", "Grace Hopper", 100.0)

        self.assertFalse(account.overdraft_protection(100.01))

    def test_rejects_non_positive_amounts(self):
        account = Account("ACC-3", "Katherine Johnson", 100.0)

        self.assertFalse(account.overdraft_protection(0))
        self.assertFalse(account.overdraft_protection(-10))

    def test_rejects_non_numeric_amounts(self):
        account = Account("ACC-4", "Mary Jackson", 100.0)

        self.assertFalse(account.overdraft_protection("10"))
        self.assertFalse(account.overdraft_protection(None))


if __name__ == "__main__":
    unittest.main()
