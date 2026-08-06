import unittest
from bank import Account

class TestOverdraftProtection(unittest.TestCase):
    def test_within_balance(self):
        a = Account(1, "A", balance=100.0)
        self.assertTrue(a.overdraft_protection(50.0))
        self.assertTrue(a.overdraft_protection(100.0))

    def test_exceeds_balance(self):
        a = Account(2, "B", balance=100.0)
        self.assertFalse(a.overdraft_protection(100.01))
        self.assertFalse(a.overdraft_protection(500))

    def test_invalid_amount(self):
        a = Account(3, "C", balance=10.0)
        self.assertFalse(a.overdraft_protection(-1))
        self.assertFalse(a.overdraft_protection("nope"))

if __name__ == "__main__":
    unittest.main()
