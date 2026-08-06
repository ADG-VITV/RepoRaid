import unittest
from bank import Bank, Account

class TestGetAccount(unittest.TestCase):
    def test_finds_account(self):
        b = Bank("X")
        a = Account(42, "Ada", 10.0)
        b.accounts = [a]
        self.assertIs(b.get_account(42), a)

    def test_missing_returns_none(self):
        b = Bank("X")
        b.accounts = [Account(1, "A", 0.0)]
        self.assertIsNone(b.get_account(99))

if __name__ == "__main__":
    unittest.main()
