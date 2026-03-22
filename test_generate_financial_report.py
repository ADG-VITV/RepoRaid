import unittest
from bank import BankEmployee


class TestGenerateFinancialReport(unittest.TestCase):
    """Tests for BankEmployee.generate_financial_report()"""

    def setUp(self):
        self.employee = BankEmployee(1, "Alice", "Manager")

    def test_returns_correct_string(self):
        result = self.employee.generate_financial_report()
        self.assertEqual(result, "Financial Report Generated")

    def test_return_type_is_string(self):
        result = self.employee.generate_financial_report()
        self.assertIsInstance(result, str)

    def test_multiple_calls_return_same_result(self):
        result1 = self.employee.generate_financial_report()
        result2 = self.employee.generate_financial_report()
        self.assertEqual(result1, result2)

    def test_different_employees_same_result(self):
        employee2 = BankEmployee(2, "Bob", "Teller")
        self.assertEqual(
            self.employee.generate_financial_report(),
            employee2.generate_financial_report(),
        )


if __name__ == "__main__":
    unittest.main()
