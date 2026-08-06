import unittest
from unittest.mock import patch
from game import SpaceGame, Alien, Player

class TestCombat(unittest.TestCase):
    def test_player_wins_when_alien_dies_first(self):
        g = SpaceGame()
        g.player = Player()
        g.player.health = 100
        alien = Alien("Martian", health=10, attack=5)
        # player always deals 15, alien would deal 3 but dies first
        with patch("game.random.randint", side_effect=[15, 10]):
            result = g.combat(alien)
        self.assertEqual(result, "win")
        self.assertLessEqual(alien.health, 0)
        self.assertGreaterEqual(g.player.gold, 10)

    def test_player_loses_when_health_reaches_zero(self):
        g = SpaceGame()
        g.player = Player()
        g.player.health = 5
        alien = Alien("Zorgon", health=100, attack=15)
        # player dmg 5, alien dmg 15 -> player dies
        with patch("game.random.randint", side_effect=[5, 15]):
            result = g.combat(alien)
        self.assertEqual(result, "lose")
        self.assertLessEqual(g.player.health, 0)

if __name__ == "__main__":
    unittest.main()
