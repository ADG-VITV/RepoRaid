import unittest

from bank import Account


class ApplyInterestTests(unittest.TestCase):
    def setUp(self):
        self.account = Account("ACC-003", "Nils", 200.0)

    def test_apply_interest_returns_interest_and_updates_balance(self):
        interest = self.account.apply_interest(0.1)

        self.assertEqual(interest, 20.0)
        self.assertEqual(self.account.balance, 220.0)
        self.assertEqual(self.account.transactions, [("Deposit", 20.0)])

    def test_apply_interest_allows_zero_rate(self):
        interest = self.account.apply_interest(0.0)

        self.assertEqual(interest, 0.0)
        self.assertEqual(self.account.balance, 200.0)
        self.assertEqual(self.account.transactions, [("Deposit", 0.0)])

    def test_apply_interest_works_with_zero_balance(self):
        self.account.balance = 0.0

        interest = self.account.apply_interest(0.2)

        self.assertEqual(interest, 0.0)
        self.assertEqual(self.account.balance, 0.0)
        self.assertEqual(self.account.transactions, [("Deposit", 0.0)])

    def test_apply_interest_rejects_non_numeric_rate(self):
        result = self.account.apply_interest("0.1")

        self.assertFalse(result)
        self.assertEqual(self.account.balance, 200.0)
        self.assertEqual(self.account.transactions, [])


if __name__ == "__main__":
    unittest.main()
