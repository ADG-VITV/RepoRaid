import unittest

from bank import BankEmployee


class BankEmployeeAccountDetailsTest(unittest.TestCase):
    def test_view_account_details_returns_account_number(self):
        employee = BankEmployee(1, "Ada", "manager")

        self.assertEqual(employee.view_account_details("ACC-1001"), "ACC-1001")


if __name__ == "__main__":
    unittest.main()
