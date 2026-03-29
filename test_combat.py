from game import Alien, SpaceGame


def test_combat_loots_alien_after_player_victory(monkeypatch, capsys):
    game = SpaceGame()
    alien = Alien("Martian", 10, 5)
    loot_calls = []

    def fake_attack_alien(target):
        target.health = 0

    def fake_loot_alien(target):
        loot_calls.append(target.name)

    monkeypatch.setattr(game, "attack_alien", fake_attack_alien)
    monkeypatch.setattr(game, "loot_alien", fake_loot_alien)

    result = game.combat(alien)

    assert result is True
    assert loot_calls == ["Martian"]
    output = capsys.readouterr().out
    assert "A hostile Martian appears!" in output
    assert "You defeated the Martian!" in output


def test_combat_returns_false_when_player_is_defeated(monkeypatch, capsys):
    game = SpaceGame()
    alien = Alien("Zorgon", 100, 15)

    monkeypatch.setattr(game, "attack_alien", lambda target: None)

    def fake_attack_player(player):
        player.health = 0

    monkeypatch.setattr(alien, "attack_player", fake_attack_player)
    monkeypatch.setattr(game, "loot_alien", lambda target: (_ for _ in ()).throw(AssertionError("loot should not run")))

    result = game.combat(alien)

    assert result is False
    assert "You were defeated in combat!" in capsys.readouterr().out


def test_combat_runs_multiple_rounds_until_alien_is_defeated(monkeypatch):
    game = SpaceGame()
    alien = Alien("Venusian", 20, 8)
    attack_rounds = []
    loot_calls = []

    def fake_attack_alien(target):
        attack_rounds.append(target.health)
        target.health -= 10

    monkeypatch.setattr(game, "attack_alien", fake_attack_alien)
    monkeypatch.setattr(alien, "attack_player", lambda player: setattr(player, "health", player.health - 4))
    monkeypatch.setattr(game, "loot_alien", lambda target: loot_calls.append(target.health))

    result = game.combat(alien)

    assert result is True
    assert attack_rounds == [20, 10]
    assert loot_calls == [0]
    assert game.player.health == 96


def test_combat_skips_enemy_turn_after_finishing_blow(monkeypatch):
    game = SpaceGame()
    alien = Alien("Void Entity", 5, 10)
    enemy_turns = []

    monkeypatch.setattr(game, "attack_alien", lambda target: setattr(target, "health", 0))
    monkeypatch.setattr(alien, "attack_player", lambda player: enemy_turns.append("called"))
    monkeypatch.setattr(game, "loot_alien", lambda target: None)

    result = game.combat(alien)

    assert result is True
    assert enemy_turns == []
