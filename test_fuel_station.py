from game import SpaceGame


def test_fuel_station_restores_random_fuel(monkeypatch, capsys):
    game = SpaceGame()
    game.player.fuel = 30
    monkeypatch.setattr("game.random.randint", lambda low, high: 12)

    game.fuel_station()

    assert game.player.fuel == 42
    assert capsys.readouterr().out.strip() == "You refuel your ship by 12 units."


def test_fuel_station_uses_expected_bounds(monkeypatch):
    game = SpaceGame()
    bounds = []
    monkeypatch.setattr(
        "game.random.randint",
        lambda low, high: bounds.append((low, high)) or 5,
    )

    game.fuel_station()

    assert bounds == [(5, 20)]
