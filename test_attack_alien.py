from game import Alien, SpaceGame


def test_attack_alien_reduces_alien_health(monkeypatch, capsys):
    game = SpaceGame()
    alien = Alien("Martian", 30, 5)
    monkeypatch.setattr("game.random.randint", lambda low, high: 7)

    game.attack_alien(alien)

    assert alien.health == 23
    assert capsys.readouterr().out.strip() == "You attack the Martian for 7 damage!"


def test_attack_alien_uses_damage_bounds(monkeypatch):
    game = SpaceGame()
    alien = Alien("Zorgon", 100, 15)
    monkeypatch.setattr("game.random.randint", lambda low, high: high)

    game.attack_alien(alien)

    assert alien.health == 85
