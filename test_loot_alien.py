from game import Alien, SpaceGame


def test_loot_alien_collects_random_gold(monkeypatch):
    game = SpaceGame()
    alien = Alien("Martian", 0, 5)
    collected = []
    monkeypatch.setattr("game.random.randint", lambda low, high: 22)
    monkeypatch.setattr(game.player, "collect_gold", lambda amount: collected.append(amount))

    game.loot_alien(alien)

    assert collected == [22]


def test_loot_alien_uses_expected_bounds(monkeypatch):
    game = SpaceGame()
    alien = Alien("Zorgon", 0, 15)
    bounds = []
    monkeypatch.setattr(
        "game.random.randint",
        lambda low, high: bounds.append((low, high)) or 10,
    )
    monkeypatch.setattr(game.player, "collect_gold", lambda amount: None)

    game.loot_alien(alien)

    assert bounds == [(10, 50)]
