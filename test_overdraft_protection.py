"""
Tests for Account.overdraft_protection() in bank.py

Covers:
  - Normal withdrawal (within balance)
  - Withdrawal requiring overdraft
  - Withdrawal exceeding overdraft limit
  - Edge cases (zero, negative, non-numeric amounts)
  - Custom overdraft limit
  - Multiple sequential withdrawals
"""

import unittest
from bank import Account


class TestOverdraftProtection(unittest.TestCase):
    """Test suite for the overdraft_protection method."""

    def setUp(self):
        """Create a fresh account with $1000 balance before each test."""
        self.account = Account(
            account_number="ACC-001",
            account_holder="John Doe",
            balance=1000.0,
        )

    # ── Normal withdrawal (no overdraft needed) ──────────────────────────

    def test_withdrawal_within_balance(self):
        """Withdrawing less than the balance should succeed without overdraft."""
        result = self.account.overdraft_protection(500.0)
        self.assertTrue(result["success"])
        self.assertEqual(result["balance"], 500.0)
        self.assertEqual(result["overdraft_used"], 0.0)
        self.assertIn("successfully", result["message"])

    def test_withdrawal_exact_balance(self):
        """Withdrawing exactly the balance should succeed without overdraft."""
        result = self.account.overdraft_protection(1000.0)
        self.assertTrue(result["success"])
        self.assertEqual(result["balance"], 0.0)
        self.assertEqual(result["overdraft_used"], 0.0)

    # ── Withdrawal with overdraft ────────────────────────────────────────

    def test_withdrawal_uses_overdraft(self):
        """Withdrawing more than balance but within overdraft limit should succeed."""
        result = self.account.overdraft_protection(1200.0)
        self.assertTrue(result["success"])
        self.assertEqual(result["balance"], -200.0)
        self.assertEqual(result["overdraft_used"], 200.0)
        self.assertIn("Overdraft used", result["message"])

    def test_withdrawal_uses_full_overdraft(self):
        """Withdrawing exactly balance + overdraft limit should succeed."""
        result = self.account.overdraft_protection(1500.0)  # 1000 + 500 default
        self.assertTrue(result["success"])
        self.assertEqual(result["balance"], -500.0)
        self.assertEqual(result["overdraft_used"], 500.0)

    # ── Withdrawal exceeding overdraft ───────────────────────────────────

    def test_withdrawal_exceeds_overdraft_limit(self):
        """Withdrawing more than balance + overdraft limit should be denied."""
        result = self.account.overdraft_protection(1600.0)
        self.assertFalse(result["success"])
        self.assertEqual(result["balance"], 1000.0)  # unchanged
        self.assertEqual(result["overdraft_used"], 0.0)
        self.assertIn("denied", result["message"])

    # ── Custom overdraft limit ───────────────────────────────────────────

    def test_custom_overdraft_limit(self):
        """Custom overdraft limit should be respected."""
        result = self.account.overdraft_protection(1100.0, overdraft_limit=200.0)
        self.assertTrue(result["success"])
        self.assertEqual(result["balance"], -100.0)
        self.assertEqual(result["overdraft_used"], 100.0)

    def test_custom_overdraft_limit_exceeded(self):
        """Withdrawal exceeding a smaller custom limit should be denied."""
        result = self.account.overdraft_protection(1300.0, overdraft_limit=200.0)
        self.assertFalse(result["success"])
        self.assertEqual(result["balance"], 1000.0)

    def test_zero_overdraft_limit(self):
        """With zero overdraft limit, cannot exceed balance."""
        result = self.account.overdraft_protection(1001.0, overdraft_limit=0)
        self.assertFalse(result["success"])
        self.assertEqual(result["balance"], 1000.0)

    # ── Edge cases: invalid amounts ──────────────────────────────────────

    def test_zero_amount(self):
        """Withdrawing zero should fail."""
        result = self.account.overdraft_protection(0)
        self.assertFalse(result["success"])
        self.assertIn("Invalid", result["message"])

    def test_negative_amount(self):
        """Withdrawing a negative amount should fail."""
        result = self.account.overdraft_protection(-100)
        self.assertFalse(result["success"])
        self.assertIn("Invalid", result["message"])

    def test_string_amount(self):
        """Non-numeric amount should fail."""
        result = self.account.overdraft_protection("abc")
        self.assertFalse(result["success"])
        self.assertIn("Invalid", result["message"])

    def test_none_amount(self):
        """None amount should fail."""
        result = self.account.overdraft_protection(None)
        self.assertFalse(result["success"])

    # ── Sequential withdrawals ───────────────────────────────────────────

    def test_multiple_withdrawals(self):
        """Multiple withdrawals should accumulate correctly."""
        r1 = self.account.overdraft_protection(600.0)
        self.assertTrue(r1["success"])
        self.assertEqual(r1["balance"], 400.0)

        r2 = self.account.overdraft_protection(700.0)
        self.assertTrue(r2["success"])
        self.assertEqual(r2["balance"], -300.0)
        self.assertEqual(r2["overdraft_used"], 300.0)

        r3 = self.account.overdraft_protection(300.0)
        self.assertFalse(r3["success"])  # -300 + 500 = 200 available, 300 > 200
        self.assertEqual(r3["balance"], -300.0)

    # ── Transaction history recording ────────────────────────────────────

    def test_transaction_recorded_normal(self):
        """Normal withdrawal should record a transaction."""
        self.account.overdraft_protection(100.0)
        self.assertEqual(len(self.account.transactions), 1)
        self.assertIn("Withdrawal", self.account.transactions[0])
        self.assertNotIn("Overdraft", self.account.transactions[0])

    def test_transaction_recorded_overdraft(self):
        """Overdraft withdrawal should record transaction with overdraft info."""
        self.account.overdraft_protection(1200.0)
        self.assertEqual(len(self.account.transactions), 1)
        self.assertIn("Overdraft used", self.account.transactions[0])

    def test_failed_withdrawal_no_transaction(self):
        """Failed withdrawal should NOT record a transaction."""
        self.account.overdraft_protection(9999.0)
        self.assertEqual(len(self.account.transactions), 0)

    # ── Balance unchanged on failure ─────────────────────────────────────

    def test_balance_unchanged_on_denial(self):
        """Balance should not change when withdrawal is denied."""
        original = self.account.balance
        self.account.overdraft_protection(9999.0)
        self.assertEqual(self.account.balance, original)

    def test_balance_unchanged_on_invalid(self):
        """Balance should not change for invalid input."""
        original = self.account.balance
        self.account.overdraft_protection(-50)
        self.account.overdraft_protection(0)
        self.account.overdraft_protection("hello")
        self.assertEqual(self.account.balance, original)


if __name__ == "__main__":
    unittest.main()
