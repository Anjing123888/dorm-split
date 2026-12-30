"""Work out who has to pay whom."""

from dorm_split.ledger import Ledger


def balances(ledger: Ledger) -> dict[str, int]:
    """Net balance in fen: positive is owed money, negative owes money."""
    result = dict.fromkeys(ledger.members, 0)
    for expense in ledger.expenses:
        result[expense.payer] += expense.amount
        share, rest = divmod(expense.amount, len(expense.shared_by))
        for index, name in enumerate(expense.shared_by):
            # Leftover fen go one each to the first people in the list
            result[name] -= share + (1 if index < rest else 0)
    return result


def settle(ledger: Ledger) -> list[tuple[str, str, int]]:
    """Return (debtor, creditor, amount) transfers that clear all balances."""
    net = balances(ledger)
    debtors = [[name, -value] for name, value in net.items() if value < 0]
    creditors = [[name, value] for name, value in net.items() if value > 0]
    transfers = []
    while debtors and creditors:
        debtor, creditor = debtors[0], creditors[0]
        amount = min(debtor[1], creditor[1])
        transfers.append((debtor[0], creditor[0], amount))
        debtor[1] -= amount
        creditor[1] -= amount
        if debtor[1] == 0:
            debtors.pop(0)
        if creditor[1] == 0:
            creditors.pop(0)
    return transfers
