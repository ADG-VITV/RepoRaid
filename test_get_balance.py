import unittest
from bank import Account

class TestGetBalance(unittest.TestCase):
    def test_returns_initial_balance(self):
        a = Account(1, "A", balance=42.5)
        self.assertEqual(a.get_balance(), 42.5)

    def test_reflects_mutated_balance(self):
        a = Account(2, "B", balance=10.0)
        a.balance = 99.0
        self.assertEqual(a.get_balance(), 99.0)

    def test_zero_balance(self):
        a = Account(3, "C", balance=0.0)
        self.assertEqual(a.get_balance(), 0.0)

if __name__ == "__main__":
    unittest.main()
