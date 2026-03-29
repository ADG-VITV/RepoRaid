from game import Player


def test_collect_gold_increases_gold_and_prints_message(capsys):
    player = Player()

    player.collect_gold(25)

    assert player.gold == 25
    assert capsys.readouterr().out.strip() == "You collected 25 gold!"


def test_collect_gold_accumulates_multiple_rewards(capsys):
    player = Player()
    player.collect_gold(10)
    player.collect_gold(15)

    assert player.gold == 25
    assert capsys.readouterr().out.strip().splitlines() == [
        "You collected 10 gold!",
        "You collected 15 gold!",
    ]
