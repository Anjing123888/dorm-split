import pytest

from dorm_split.cli import main


@pytest.fixture
def cli(tmp_path):
    path = str(tmp_path / "data.json")
    return lambda *args: main(["--file", path, *args])


def test_full_flow(cli, capsys):
    assert cli("add-member", "Bat") == 0
    assert cli("add-member", "Saraa") == 0
    assert cli("add-expense", "--payer", "Bat", "--amount", "100.50") == 0
    capsys.readouterr()
    assert cli("list") == 0
    assert "#1 Bat paid 100.50 for Bat, Saraa" in capsys.readouterr().out
    assert cli("settle") == 0
    assert capsys.readouterr().out == "Saraa -> Bat: 50.25\n"
    assert cli("remove-expense", "1") == 0
    capsys.readouterr()
    assert cli("settle") == 0
    assert capsys.readouterr().out == "Nothing to settle\n"


def test_unknown_member_shows_error(cli, capsys):
    assert cli("add-expense", "--payer", "Bat", "--amount", "5") == 1
    assert "Unknown member" in capsys.readouterr().err


@pytest.mark.parametrize("amount", ["abc", "1.234", "inf", "nan"])
def test_bad_amount_is_rejected(cli, amount):
    with pytest.raises(SystemExit):
        cli("add-expense", "--payer", "Bat", "--amount", amount)
