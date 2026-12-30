import pytest

from dorm_split.ledger import Ledger
from dorm_split.storage import load_ledger, save_ledger


@pytest.fixture
def ledger():
    ledger = Ledger()
    ledger.add_member("Bat")
    ledger.add_member("Saraa")
    return ledger


def test_expense_is_shared_by_everyone_by_default(ledger):
    expense = ledger.add_expense("Bat", 10000, "food")
    assert expense.id == 1
    assert expense.shared_by == ["Bat", "Saraa"]


@pytest.mark.parametrize("name", ["", "   ", "Bat"])
def test_bad_member_name_is_rejected(ledger, name):
    with pytest.raises(ValueError):
        ledger.add_member(name)


@pytest.mark.parametrize(
    ("payer", "amount", "shared_by"),
    [("Bat", 0, None), ("Nobody", 100, None), ("Bat", 100, ["Bat", "Bat"])],
)
def test_bad_expense_is_rejected(ledger, payer, amount, shared_by):
    with pytest.raises(ValueError):
        ledger.add_expense(payer, amount, shared_by=shared_by)
    assert ledger.expenses == []


def test_remove_expense(ledger):
    ledger.add_expense("Bat", 100)
    ledger.remove_expense(1)
    assert ledger.expenses == []
    with pytest.raises(ValueError):
        ledger.remove_expense(1)


def test_save_and_load(ledger, tmp_path):
    ledger.add_expense("Saraa", 250, "water")
    path = tmp_path / "data.json"
    save_ledger(ledger, path)
    assert load_ledger(path) == ledger


def test_missing_and_damaged_files(tmp_path):
    path = tmp_path / "data.json"
    assert load_ledger(path) == Ledger()
    path.write_text("not json", encoding="utf-8")
    with pytest.raises(ValueError):
        load_ledger(path)
