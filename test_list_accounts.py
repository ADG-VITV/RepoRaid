import unittest
from bank import Bank, Account

class TestListAccounts(unittest.TestCase):
    def test_empty(self):
        b = Bank("X")
        self.assertEqual(b.list_accounts(), [])

    def test_lists_details(self):
        b = Bank("X")
        b.accounts = [Account(10, "Ada", 100.0), Account(11, "Bob", 50.0)]
        rows = b.list_accounts()
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0]["account_number"], 10)
        self.assertEqual(rows[0]["account_holder"], "Ada")
        self.assertEqual(rows[0]["balance"], 100.0)
        self.assertEqual(rows[1]["account_holder"], "Bob")

if __name__ == "__main__":
    unittest.main()
