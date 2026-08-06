import unittest
from bank import Account

class TestWithdraw(unittest.TestCase):
    def test_successful_withdraw(self):
        a = Account(1, "A", balance=100.0)
        self.assertTrue(a.withdraw(40.0))
        self.assertEqual(a.balance, 60.0)
        self.assertIn(("Withdraw", 40.0), a.transactions)

    def test_insufficient(self):
        a = Account(2, "B", balance=10.0)
        self.assertFalse(a.withdraw(50))
        self.assertEqual(a.balance, 10.0)
        self.assertEqual(a.transactions, [])

    def test_rejects_non_positive(self):
        a = Account(3, "C", balance=10.0)
        self.assertFalse(a.withdraw(0))
        self.assertFalse(a.withdraw(-1))

if __name__ == "__main__":
    unittest.main()
