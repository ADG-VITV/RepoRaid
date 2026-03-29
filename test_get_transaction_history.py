import unittest

from bank import Account


class GetTransactionHistoryTests(unittest.TestCase):
    def test_get_transaction_history_returns_all_transactions_in_order(self):
        account = Account("ACC-001", "Alice", 100.0)
        account.transactions.extend(
            [("Deposit", 100.0), ("Withdraw", 25.0), ("Transfer In", 10.0)]
        )

        result = account.get_transaction_history()

        self.assertEqual(
            result,
            [("Deposit", 100.0), ("Withdraw", 25.0), ("Transfer In", 10.0)],
        )

    def test_get_transaction_history_returns_empty_list_for_new_account(self):
        account = Account("ACC-001", "Alice", 100.0)

        result = account.get_transaction_history()

        self.assertEqual(result, [])

    def test_get_transaction_history_returns_copy_of_transactions(self):
        account = Account("ACC-001", "Alice", 100.0)
        account.transactions.append(("Deposit", 100.0))

        result = account.get_transaction_history()
        result.append(("Withdraw", 5.0))

        self.assertEqual(account.transactions, [("Deposit", 100.0)])

    def test_get_transaction_history_preserves_mixed_transaction_values(self):
        account = Account("ACC-001", "Alice", 100.0)
        account.transactions.extend([("Deposit", 50), ("Withdraw", 12.5)])

        result = account.get_transaction_history()

        self.assertEqual(result[0], ("Deposit", 50))
        self.assertEqual(result[1], ("Withdraw", 12.5))


if __name__ == "__main__":
    unittest.main()
