import unittest
from bank import Bank, Account

class TestCalculateTotalAssets(unittest.TestCase):
    def test_empty_zero(self):
        self.assertEqual(Bank("X").calculate_total_assets(), 0)

    def test_sums_balances(self):
        b = Bank("X")
        b.accounts = [Account(1, "A", 100.0), Account(2, "B", 50.5), Account(3, "C", 0.0)]
        self.assertEqual(b.calculate_total_assets(), 150.5)

if __name__ == "__main__":
    unittest.main()
