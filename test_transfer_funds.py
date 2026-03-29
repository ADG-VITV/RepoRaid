import unittest

from bank import Account, Bank


class TransferFundsTests(unittest.TestCase):
    def setUp(self):
        self.bank = Bank("RepoRaid Savings")
        self.sender = Account("ACC-001", "Alice", 150.0)
        self.receiver = Account("ACC-002", "Bob", 25.0)
        self.bank.accounts.extend([self.sender, self.receiver])

    def test_transfer_funds_moves_balance_and_records_history(self):
        result = self.bank.transfer_funds("ACC-001", "ACC-002", 40.0)

        self.assertTrue(result)
        self.assertEqual(self.sender.balance, 110.0)
        self.assertEqual(self.receiver.balance, 65.0)
        self.assertEqual(self.sender.transactions[-1], ("Transfer Out", 40.0))
        self.assertEqual(self.receiver.transactions[-1], ("Transfer In", 40.0))
        self.assertEqual(
            self.bank.transactions[-1],
            {
                "from_account": "ACC-001",
                "to_account": "ACC-002",
                "amount": 40.0,
                "type": "Transfer",
            },
        )

    def test_transfer_funds_rejects_insufficient_balance(self):
        result = self.bank.transfer_funds("ACC-001", "ACC-002", 500.0)

        self.assertFalse(result)
        self.assertEqual(self.sender.balance, 150.0)
        self.assertEqual(self.receiver.balance, 25.0)
        self.assertEqual(self.bank.transactions, [])

    def test_transfer_funds_rejects_missing_account(self):
        result = self.bank.transfer_funds("ACC-404", "ACC-002", 10.0)

        self.assertFalse(result)
        self.assertEqual(self.sender.balance, 150.0)
        self.assertEqual(self.receiver.balance, 25.0)
        self.assertEqual(self.bank.transactions, [])

    def test_transfer_funds_rejects_non_positive_amounts(self):
        self.assertFalse(self.bank.transfer_funds("ACC-001", "ACC-002", 0))
        self.assertFalse(self.bank.transfer_funds("ACC-001", "ACC-002", -5))
        self.assertFalse(self.bank.transfer_funds("ACC-001", "ACC-002", "10"))
        self.assertEqual(self.sender.balance, 150.0)
        self.assertEqual(self.receiver.balance, 25.0)
        self.assertEqual(self.bank.transactions, [])


if __name__ == "__main__":
    unittest.main()
