import unittest
from bank import Bank, Account

class TestGenerateAccountStatement(unittest.TestCase):
    def test_returns_history(self):
        b = Bank("X")
        a = Account(5, "A", 0.0)
        a.transactions = [("Deposit", 10.0), ("Withdraw", 3.0)]
        b.accounts = [a]
        self.assertEqual(b.generate_account_statement(5), [("Deposit", 10.0), ("Withdraw", 3.0)])

    def test_missing_none(self):
        b = Bank("X")
        self.assertIsNone(b.generate_account_statement(1))

if __name__ == "__main__":
    unittest.main()
