from game import SpaceGame


def test_black_hole_displays_expected_message(capsys):
    game = SpaceGame()

    game.black_hole()

    assert capsys.readouterr().out.strip() == "A black hole is nearby! Will you attempt to study it or flee?"
