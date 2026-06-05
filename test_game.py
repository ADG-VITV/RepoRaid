import io
import unittest
from contextlib import redirect_stdout

from game import Player


class PlayerStatusTest(unittest.TestCase):
    def capture_status(self, player):
        output = io.StringIO()

        with redirect_stdout(output):
            player.check_status()

        return output.getvalue().splitlines()

    def test_check_status_displays_none_when_no_items(self):
        player = Player()

        self.assertEqual(
            self.capture_status(player),
            [
                "Health: 100",
                "Fuel: 50",
                "Gold: 0",
                "Items: None",
                "Oxygen: 100",
                "XP: 0",
                "Level: 1",
            ],
        )

    def test_check_status_displays_inventory_items(self):
        player = Player()
        player.health = 80
        player.fuel = 35
        player.gold = 120
        player.items = ["laser", "medkit"]
        player.oxygen = 70
        player.xp = 45
        player.level = 2

        self.assertEqual(
            self.capture_status(player),
            [
                "Health: 80",
                "Fuel: 35",
                "Gold: 120",
                "Items: laser, medkit",
                "Oxygen: 70",
                "XP: 45",
                "Level: 2",
            ],
        )


if __name__ == "__main__":
    unittest.main()
