"""
Tests for Account.apply_interest — drives the real method on bank.Account.
Bounty: https://github.com/ADG-VITV/RepoRaid/issues/35
"""
import unittest

from bank import Account


class TestApplyInterest(unittest.TestCase):
    def test_applies_positive_rate_to_balance(self):
        acct = Account(1001, "Alice", balance=1000.0)
        interest = acct.apply_interest(0.05)
        self.assertEqual(interest, 50.0)
        self.assertEqual(acct.balance, 1050.0)

    def test_records_interest_transaction(self):
        acct = Account(1002, "Bob", balance=200.0)
        interest = acct.apply_interest(0.10)
        self.assertEqual(interest, 20.0)
        self.assertIn(("Interest", 20.0), acct.transactions)
        self.assertEqual(acct.transactions[-1], ("Interest", interest))

    def test_zero_rate_is_noop_amount_but_records_zero_interest(self):
        acct = Account(1003, "Carol", balance=500.0)
        interest = acct.apply_interest(0.0)
        self.assertEqual(interest, 0.0)
        self.assertEqual(acct.balance, 500.0)
        self.assertEqual(acct.transactions[-1], ("Interest", 0.0))

    def test_negative_rate_rejected_no_mutation(self):
        acct = Account(1004, "Dan", balance=300.0)
        before_tx = list(acct.transactions)
        result = acct.apply_interest(-0.05)
        self.assertIs(result, False)
        self.assertEqual(acct.balance, 300.0)
        self.assertEqual(acct.transactions, before_tx)

    def test_invalid_rate_rejected(self):
        acct = Account(1005, "Eve", balance=100.0)
        self.assertIs(acct.apply_interest("not-a-rate"), False)
        self.assertEqual(acct.balance, 100.0)
        self.assertEqual(acct.transactions, [])

    def test_none_rate_rejected(self):
        acct = Account(1006, "Frank", balance=100.0)
        self.assertIs(acct.apply_interest(None), False)
        self.assertEqual(acct.balance, 100.0)

    def test_compound_sequential_applications(self):
        acct = Account(1007, "Grace", balance=1000.0)
        acct.apply_interest(0.10)  # -> 1100
        acct.apply_interest(0.10)  # -> 1210
        self.assertAlmostEqual(acct.balance, 1210.0)
        self.assertEqual(len([t for t in acct.transactions if t[0] == "Interest"]), 2)

    def test_zero_balance_earns_zero(self):
        acct = Account(1008, "Hank", balance=0.0)
        interest = acct.apply_interest(0.25)
        self.assertEqual(interest, 0.0)
        self.assertEqual(acct.balance, 0.0)


if __name__ == "__main__":
    unittest.main()
