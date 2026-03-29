from game import SpaceGame


def test_empty_planet_displays_expected_message(capsys):
    game = SpaceGame()

    game.empty_planet()

    assert capsys.readouterr().out.strip() == "This planet is barren. Nothing to see here."
