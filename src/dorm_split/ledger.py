"""Members and expenses of one dorm room. Money is stored in fen (integers)."""

from dataclasses import dataclass, field


@dataclass
class Expense:
    id: int
    payer: str
    amount: int
    note: str
    shared_by: list[str]


@dataclass
class Ledger:
    members: list[str] = field(default_factory=list)
    expenses: list[Expense] = field(default_factory=list)

    def add_member(self, name: str) -> None:
        name = name.strip()
        if not name:
            raise ValueError("Member name cannot be empty")
        if name in self.members:
            raise ValueError(f"Member already exists: {name}")
        self.members.append(name)

    def add_expense(
        self,
        payer: str,
        amount: int,
        note: str = "",
        shared_by: list[str] | None = None,
    ) -> Expense:
        shared_by = list(shared_by or self.members)
        if amount <= 0:
            raise ValueError("Amount must be positive")
        for name in [payer, *shared_by]:
            if name not in self.members:
                raise ValueError(f"Unknown member: {name}")
        if len(set(shared_by)) != len(shared_by):
            raise ValueError("A member is listed twice")
        next_id = max((e.id for e in self.expenses), default=0) + 1
        expense = Expense(next_id, payer, amount, note, shared_by)
        self.expenses.append(expense)
        return expense

    def remove_expense(self, expense_id: int) -> None:
        for expense in self.expenses:
            if expense.id == expense_id:
                self.expenses.remove(expense)
                return
        raise ValueError(f"No expense with id {expense_id}")
