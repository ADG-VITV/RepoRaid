import unittest

from bank import Account, Bank


class GetAccountTests(unittest.TestCase):
    def test_get_account_returns_matching_account(self):
        bank = Bank("RepoRaid Savings")
        alice = Account(1001, "Alice", 120.0)
        bob = Account(1002, "Bob", 50.0)
        bank.accounts.extend([alice, bob])

        result = bank.get_account(1002)

        self.assertIs(result, bob)
        self.assertEqual(result.account_holder, "Bob")
        self.assertEqual(result.balance, 50.0)

    def test_get_account_returns_none_when_not_found(self):
        bank = Bank("RepoRaid Savings")
        bank.accounts.append(Account(1001, "Alice", 120.0))

        result = bank.get_account(9999)

        self.assertIsNone(result)

    def test_get_account_handles_empty_bank(self):
        bank = Bank("RepoRaid Savings")

        result = bank.get_account(1001)

        self.assertIsNone(result)

    def test_get_account_matches_string_account_numbers(self):
        bank = Bank("RepoRaid Savings")
        account = Account("ACC-1001", "Alice", 120.0)
        bank.accounts.append(account)

        result = bank.get_account("ACC-1001")

        self.assertIs(result, account)


if __name__ == "__main__":
    unittest.main()
