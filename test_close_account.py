import unittest
from bank import Bank, Account

class TestCloseAccount(unittest.TestCase):
    def test_closes_existing(self):
        b = Bank("X")
        b.accounts = [Account(1, "A", 10.0), Account(2, "B", 20.0)]
        self.assertTrue(b.close_account(1))
        self.assertEqual(len(b.accounts), 1)
        self.assertEqual(b.accounts[0].account_number, 2)

    def test_missing_returns_false(self):
        b = Bank("X")
        b.accounts = [Account(1, "A", 10.0)]
        self.assertFalse(b.close_account(99))
        self.assertEqual(len(b.accounts), 1)

if __name__ == "__main__":
    unittest.main()
