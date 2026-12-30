from dorm_split.ledger import Ledger
from dorm_split.settle import balances, settle


def make_ledger(*names):
    ledger = Ledger()
    for name in names:
        ledger.add_member(name)
    return ledger


def test_two_people():
    ledger = make_ledger("Bat", "Saraa")
    ledger.add_expense("Bat", 10000)
    assert settle(ledger) == [("Saraa", "Bat", 5000)]


def test_leftover_fen_are_not_lost():
    ledger = make_ledger("Bat", "Saraa", "Dorj")
    ledger.add_expense("Bat", 100)
    assert balances(ledger) == {"Bat": 66, "Saraa": -33, "Dorj": -33}
    assert sum(balances(ledger).values()) == 0


def test_shared_by_only_some_members():
    ledger = make_ledger("Bat", "Saraa", "Dorj")
    ledger.add_expense("Bat", 600, shared_by=["Saraa", "Dorj"])
    assert settle(ledger) == [("Saraa", "Bat", 300), ("Dorj", "Bat", 300)]


def test_debts_cancel_out():
    ledger = make_ledger("Bat", "Saraa")
    ledger.add_expense("Bat", 500)
    ledger.add_expense("Saraa", 500)
    assert settle(ledger) == []


def test_empty_ledger():
    assert settle(Ledger()) == []
