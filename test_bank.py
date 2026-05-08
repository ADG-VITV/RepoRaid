import unittest

from bank import Account, Bank


class TestBankListAccounts(unittest.TestCase):
    def test_list_accounts_returns_empty_list_when_no_accounts_exist(self):
        bank = Bank("Test Bank")

        self.assertEqual(bank.list_accounts(), [])

    def test_list_accounts_returns_account_details(self):
        bank = Bank("Test Bank")
        bank.accounts = [
            Account("ACC001", "Ada Lovelace", 1250.75),
            Account("ACC002", "Grace Hopper", 500.0),
        ]

        self.assertEqual(
            bank.list_accounts(),
            [
                {
                    "account_number": "ACC001",
                    "account_holder": "Ada Lovelace",
                    "balance": 1250.75,
                },
                {
                    "account_number": "ACC002",
                    "account_holder": "Grace Hopper",
                    "balance": 500.0,
                },
            ],
        )

    def test_list_accounts_does_not_mutate_accounts(self):
        bank = Bank("Test Bank")
        account = Account("ACC001", "Ada Lovelace", 1250.75)
        bank.accounts = [account]

        listed_accounts = bank.list_accounts()
        listed_accounts[0]["balance"] = 0

        self.assertEqual(account.balance, 1250.75)


if __name__ == "__main__":
    unittest.main()
