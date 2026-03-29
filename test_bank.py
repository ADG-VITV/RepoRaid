import unittest

from bank import Account


class UpdateContactInformationTests(unittest.TestCase):
    def setUp(self):
        self.account = Account("ACC-001", "Nils", 100.0)

    def test_account_starts_with_empty_contact_information(self):
        self.assertEqual(self.account.contact_information, {})

    def test_update_contact_information_merges_valid_fields(self):
        result = self.account.update_contact_information(
            {"email": "nils@example.com", "phone": "+49-123"}
        )

        self.assertTrue(result)
        self.assertEqual(
            self.account.contact_information,
            {"email": "nils@example.com", "phone": "+49-123"},
        )

    def test_update_contact_information_preserves_existing_fields(self):
        self.account.contact_information = {
            "email": "old@example.com",
            "city": "Berlin",
        }

        result = self.account.update_contact_information({"email": "new@example.com"})

        self.assertTrue(result)
        self.assertEqual(
            self.account.contact_information,
            {"email": "new@example.com", "city": "Berlin"},
        )

    def test_update_contact_information_rejects_non_dict_input(self):
        original = {"email": "nils@example.com"}
        self.account.contact_information = dict(original)

        result = self.account.update_contact_information(["not", "a", "dict"])

        self.assertFalse(result)
        self.assertEqual(self.account.contact_information, original)


if __name__ == "__main__":
    unittest.main()
