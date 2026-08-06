import unittest
from bank import Bank, Account

class TestCreateAccount(unittest.TestCase):
    def test_creates_and_returns_unique_number(self):
        b = Bank("X")
        n1 = b.create_account("Ada", 100)
        n2 = b.create_account("Bob", 50)
        self.assertNotEqual(n1, n2)
        self.assertEqual(len(b.accounts), 2)
        self.assertEqual(b.accounts[0].account_holder, "Ada")
        self.assertEqual(b.accounts[0].balance, 100.0)
        self.assertEqual(b.accounts[1].balance, 50.0)

    def test_unique_against_existing_numbers(self):
        b = Bank("X")
        b.accounts = [Account(1, "Z", 0.0)]
        n = b.create_account("Y", 10)
        self.assertEqual(n, 2)

if __name__ == "__main__":
    unittest.main()
