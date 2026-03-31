from game import SpaceGame


def test_find_resources_collects_random_gold(monkeypatch):
    game = SpaceGame()
    collected = []
    monkeypatch.setattr("game.random.randint", lambda low, high: 17)
    monkeypatch.setattr(game.player, "collect_gold", lambda amount: collected.append(amount))

    game.find_resources()

    assert collected == [17]


def test_find_resources_uses_expected_bounds(monkeypatch):
    game = SpaceGame()
    bounds = []
    monkeypatch.setattr(
        "game.random.randint",
        lambda low, high: bounds.append((low, high)) or 5,
    )
    monkeypatch.setattr(game.player, "collect_gold", lambda amount: None)

    game.find_resources()

    assert bounds == [(5, 50)]
