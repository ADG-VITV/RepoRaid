from game import SpaceGame


def test_space_pirates_displays_expected_message(capsys):
    game = SpaceGame()

    game.space_pirates()

    assert capsys.readouterr().out.strip() == "Pirates attack your ship! Will you fight or escape?"
