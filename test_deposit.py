import unittest

from bank import Account


class DepositTests(unittest.TestCase):
    def setUp(self):
        self.account = Account("ACC-002", "Nils", 100.0)

    def test_deposit_increases_balance_and_records_transaction(self):
        result = self.account.deposit(25.5)

        self.assertTrue(result)
        self.assertEqual(self.account.balance, 125.5)
        self.assertEqual(self.account.transactions, [("Deposit", 25.5)])

    def test_deposit_rejects_zero_amount(self):
        result = self.account.deposit(0)

        self.assertFalse(result)
        self.assertEqual(self.account.balance, 100.0)
        self.assertEqual(self.account.transactions, [])

    def test_deposit_rejects_negative_amount(self):
        result = self.account.deposit(-10)

        self.assertFalse(result)
        self.assertEqual(self.account.balance, 100.0)
        self.assertEqual(self.account.transactions, [])

    def test_deposit_rejects_non_numeric_amount(self):
        result = self.account.deposit("100")

        self.assertFalse(result)
        self.assertEqual(self.account.balance, 100.0)
        self.assertEqual(self.account.transactions, [])


if __name__ == "__main__":
    unittest.main()
