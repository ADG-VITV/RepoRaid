import unittest

from bank import Account


class TestAccountContactInformation(unittest.TestCase):
    def test_contact_information_starts_empty(self):
        account = Account("ACC-1", "Ada Lovelace", 100.0)

        self.assertEqual(account.contact_information, {})

    def test_update_contact_information_adds_fields(self):
        account = Account("ACC-1", "Ada Lovelace", 100.0)

        result = account.update_contact_information({
            "email": "ada@example.com",
            "phone": "+1-555-0100",
        })

        self.assertTrue(result)
        self.assertEqual(account.contact_information["email"], "ada@example.com")
        self.assertEqual(account.contact_information["phone"], "+1-555-0100")

    def test_update_contact_information_merges_partial_updates(self):
        account = Account("ACC-1", "Ada Lovelace", 100.0)
        account.update_contact_information({"email": "ada@example.com"})

        result = account.update_contact_information({"address": "12 Analytical Engine Way"})

        self.assertTrue(result)
        self.assertEqual(
            account.contact_information,
            {
                "email": "ada@example.com",
                "address": "12 Analytical Engine Way",
            },
        )

    def test_update_contact_information_rejects_invalid_payloads(self):
        account = Account("ACC-1", "Ada Lovelace", 100.0)

        self.assertFalse(account.update_contact_information(None))
        self.assertFalse(account.update_contact_information([]))
        self.assertFalse(account.update_contact_information({}))
        self.assertEqual(account.contact_information, {})

    def test_update_contact_information_rejects_invalid_fields_without_mutating(self):
        account = Account("ACC-1", "Ada Lovelace", 100.0)
        account.update_contact_information({"email": "ada@example.com"})

        self.assertFalse(account.update_contact_information({"phone": None}))
        self.assertFalse(account.update_contact_information({"": "missing-key"}))
        self.assertEqual(account.contact_information, {"email": "ada@example.com"})


if __name__ == "__main__":
    unittest.main()
