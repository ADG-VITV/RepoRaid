from game import SpaceGame


def test_asteroid_field_displays_expected_message(capsys):
    game = SpaceGame()

    game.asteroid_field()

    assert capsys.readouterr().out.strip() == "You navigate through an asteroid field, avoiding collisions!"
