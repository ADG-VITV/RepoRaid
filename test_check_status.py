import io
import unittest
from contextlib import redirect_stdout

from game import Player


class CheckStatusTests(unittest.TestCase):
    def test_check_status_prints_all_fields_and_none_for_empty_items(self):
        player = Player()

        output = io.StringIO()
        with redirect_stdout(output):
            player.check_status()

        self.assertEqual(
            output.getvalue().splitlines(),
            [
                "Health: 100",
                "Fuel: 50",
                "Gold: 0",
                "Oxygen: 100",
                "XP: 0",
                "Level: 1",
                "Items: None",
            ],
        )

    def test_check_status_prints_inventory_when_items_exist(self):
        player = Player()
        player.items = ["medkit", "scanner"]

        output = io.StringIO()
        with redirect_stdout(output):
            player.check_status()

        self.assertEqual(output.getvalue().splitlines()[-1], "Items: ['medkit', 'scanner']")


if __name__ == "__main__":
    unittest.main()
