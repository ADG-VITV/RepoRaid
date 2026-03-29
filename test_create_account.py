import unittest

from bank import Bank


class CreateAccountTests(unittest.TestCase):
    def test_create_account_adds_account_and_returns_unique_number(self):
        bank = Bank("RepoRaid Savings")

        first_number = bank.create_account("Alice", 100)
        second_number = bank.create_account("Bob", 50.5)

        self.assertEqual(first_number, 1001)
        self.assertEqual(second_number, 1002)
        self.assertEqual(len(bank.accounts), 2)
        self.assertEqual(bank.accounts[0].account_holder, "Alice")
        self.assertEqual(bank.accounts[0].balance, 100.0)
        self.assertEqual(bank.accounts[1].account_holder, "Bob")
        self.assertEqual(bank.accounts[1].balance, 50.5)

    def test_create_account_uses_highest_existing_number(self):
        bank = Bank("RepoRaid Savings")
        bank.create_account("Alice", 100)
        bank.accounts[0].account_number = 1500

        next_number = bank.create_account("Bob", 10)

        self.assertEqual(next_number, 1501)
        self.assertEqual(bank.accounts[-1].account_number, 1501)

    def test_create_account_rejects_negative_initial_balance(self):
        bank = Bank("RepoRaid Savings")

        result = bank.create_account("Alice", -1)

        self.assertIsNone(result)
        self.assertEqual(bank.accounts, [])

    def test_create_account_rejects_invalid_inputs(self):
        bank = Bank("RepoRaid Savings")

        self.assertIsNone(bank.create_account("", 10))
        self.assertIsNone(bank.create_account("Alice", "10"))
        self.assertEqual(bank.accounts, [])


if __name__ == "__main__":
    unittest.main()
