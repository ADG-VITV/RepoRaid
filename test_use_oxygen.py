from game import Player


def test_use_oxygen_reduces_supply_by_ten(capsys):
    player = Player()
    player.oxygen = 80

    result = player.use_oxygen()

    assert result is True
    assert player.oxygen == 70
    assert capsys.readouterr().out.strip() == "You use 10 oxygen. Oxygen left: 70"


def test_use_oxygen_blocks_when_supply_too_low(capsys):
    player = Player()
    player.oxygen = 5

    result = player.use_oxygen()

    assert result is False
    assert player.oxygen == 5
    assert capsys.readouterr().out.strip() == "Not enough oxygen supply!"
