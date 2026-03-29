from game import Alien, Player


def test_attack_player_reduces_health_by_random_damage(monkeypatch, capsys):
    player = Player()
    alien = Alien("Martian", 30, 8)

    monkeypatch.setattr("game.random.randint", lambda low, high: 6)

    alien.attack_player(player)

    assert player.health == 94
    captured = capsys.readouterr()
    assert captured.out.strip() == "Martian attacks you for 6 damage!"


def test_attack_player_uses_minimum_damage_bound(monkeypatch):
    player = Player()
    alien = Alien("Zorgon", 100, 15)

    monkeypatch.setattr("game.random.randint", lambda low, high: low)

    alien.attack_player(player)

    assert player.health == 97


def test_attack_player_uses_maximum_damage_bound(monkeypatch):
    player = Player()
    alien = Alien("Void Entity", 70, 10)

    monkeypatch.setattr("game.random.randint", lambda low, high: high)

    alien.attack_player(player)

    assert player.health == 90


def test_attack_player_accumulates_damage_over_multiple_attacks(monkeypatch):
    player = Player()
    alien = Alien("Cybertronian", 40, 6)
    damage_values = iter([3, 5])

    monkeypatch.setattr("game.random.randint", lambda low, high: next(damage_values))

    alien.attack_player(player)
    alien.attack_player(player)

    assert player.health == 92
