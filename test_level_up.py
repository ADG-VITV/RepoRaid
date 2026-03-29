from game import Player


def test_level_up_increases_level_and_resets_xp(capsys):
    player = Player()
    player.xp = 100

    player.level_up()

    assert player.level == 2
    assert player.xp == 0
    assert capsys.readouterr().out.strip() == "You leveled up to level 2!"


def test_level_up_requires_enough_xp(capsys):
    player = Player()
    player.xp = 99

    player.level_up()

    assert player.level == 1
    assert player.xp == 99
    assert capsys.readouterr().out.strip() == "Not enough XP to level up."
