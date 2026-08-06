import unittest
from bank import Account

class TestDeposit(unittest.TestCase):
    def test_positive_deposit(self):
        a = Account(1, "A", balance=100.0)
        self.assertTrue(a.deposit(50.0))
        self.assertEqual(a.balance, 150.0)
        self.assertIn(("Deposit", 50.0), a.transactions)

    def test_rejects_zero_and_negative(self):
        a = Account(2, "B", balance=10.0)
        self.assertFalse(a.deposit(0))
        self.assertFalse(a.deposit(-5))
        self.assertEqual(a.balance, 10.0)
        self.assertEqual(a.transactions, [])

    def test_rejects_invalid(self):
        a = Account(3, "C", balance=1.0)
        self.assertFalse(a.deposit("x"))
        self.assertEqual(a.balance, 1.0)

if __name__ == "__main__":
    unittest.main()
