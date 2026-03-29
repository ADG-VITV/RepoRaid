from game import SpaceGame


def test_ancient_ruins_displays_expected_message(capsys):
    game = SpaceGame()

    game.ancient_ruins()

    assert capsys.readouterr().out.strip() == "You discovered ancient alien ruins with hidden technology!"
