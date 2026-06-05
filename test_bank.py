import unittest

from bank import Account, Bank


class BankTotalAssetsTest(unittest.TestCase):
    def test_calculate_total_assets_sums_all_account_balances(self):
        bank = Bank("RepoRaid Bank")
        bank.accounts = [
            Account(1, "Ada", 125.50),
            Account(2, "Grace", 74.50),
            Account(3, "Linus", 0),
        ]

        self.assertEqual(bank.calculate_total_assets(), 200.0)

    def test_calculate_total_assets_returns_zero_without_accounts(self):
        bank = Bank("Empty Bank")

        self.assertEqual(bank.calculate_total_assets(), 0)


if __name__ == "__main__":
    unittest.main()
