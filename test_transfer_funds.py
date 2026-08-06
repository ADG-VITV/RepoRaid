import unittest
from bank import Bank, Account

class TestTransferFunds(unittest.TestCase):
    def setUp(self):
        self.b = Bank("X")
        self.b.accounts = [Account(1, "A", 100.0), Account(2, "B", 20.0)]

    def test_successful_transfer(self):
        self.assertTrue(self.b.transfer_funds(1, 2, 30))
        self.assertEqual(self.b.accounts[0].balance, 70.0)
        self.assertEqual(self.b.accounts[1].balance, 50.0)

    def test_insufficient_funds(self):
        self.assertFalse(self.b.transfer_funds(1, 2, 1000))
        self.assertEqual(self.b.accounts[0].balance, 100.0)

    def test_missing_account(self):
        self.assertFalse(self.b.transfer_funds(1, 99, 10))

if __name__ == "__main__":
    unittest.main()
