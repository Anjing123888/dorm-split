"""Save and load the ledger as a JSON file."""

import json
from dataclasses import asdict
from pathlib import Path

from dorm_split.ledger import Expense, Ledger


def save_ledger(ledger: Ledger, path: Path) -> None:
    text = json.dumps(asdict(ledger), ensure_ascii=False, indent=2)
    path.write_text(text, encoding="utf-8")


def load_ledger(path: Path) -> Ledger:
    if not path.exists():
        return Ledger()
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        expenses = [Expense(**item) for item in data["expenses"]]
        return Ledger(members=data["members"], expenses=expenses)
    except (json.JSONDecodeError, KeyError, TypeError) as error:
        raise ValueError(f"Damaged data file: {path}") from error
