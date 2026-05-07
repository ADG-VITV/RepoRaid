import unittest

from bank import Account, Bank


class CloseAccountTest(unittest.TestCase):
    def test_close_account_removes_matching_account(self):
        bank = Bank("RepoRaid Bank")
        first = Account(1, "Alice", 100.0)
        second = Account(2, "Bob", 250.0)
        bank.accounts = [first, second]

        result = bank.close_account(1)

        self.assertTrue(result)
        self.assertEqual(bank.accounts, [second])

    def test_close_account_returns_false_when_account_is_missing(self):
        bank = Bank("RepoRaid Bank")
        existing = Account(1, "Alice", 100.0)
        bank.accounts = [existing]

        result = bank.close_account(99)

        self.assertFalse(result)
        self.assertEqual(bank.accounts, [existing])


if __name__ == "__main__":
    unittest.main()
