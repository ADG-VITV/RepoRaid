from game import SpaceGame


def test_lost_colony_displays_expected_message(capsys):
    game = SpaceGame()

    game.lost_colony()

    assert capsys.readouterr().out.strip() == "You find a lost human colony struggling to survive."
