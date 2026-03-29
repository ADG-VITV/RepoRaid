from game import Alien, SpaceGame


def test_alien_encounter_creates_alien_and_starts_combat(monkeypatch, capsys):
    game = SpaceGame()
    alien = Alien("Martian", 30, 5)
    combat_calls = []

    monkeypatch.setattr(game, "create_alien", lambda: alien)
    monkeypatch.setattr(game, "combat", lambda target: combat_calls.append(target))

    game.alien_encounter()

    assert combat_calls == [alien]
    assert capsys.readouterr().out.strip() == "You encounter a hostile Martian!"


def test_alien_encounter_uses_generated_alien_name(monkeypatch, capsys):
    game = SpaceGame()
    alien = Alien("Void Entity", 70, 10)

    monkeypatch.setattr(game, "create_alien", lambda: alien)
    monkeypatch.setattr(game, "combat", lambda target: None)

    game.alien_encounter()

    assert "Void Entity" in capsys.readouterr().out
