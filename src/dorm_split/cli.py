"""Command-line interface of dorm-split."""

import argparse
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path

from dorm_split.ledger import Ledger
from dorm_split.settle import settle
from dorm_split.storage import load_ledger, save_ledger


def parse_amount(text: str) -> int:
    """Turn yuan text such as "12.5" into fen."""
    try:
        fen = Decimal(text) * 100
    except InvalidOperation:
        raise argparse.ArgumentTypeError(f"not a number: {text}") from None
    if not fen.is_finite() or fen != fen.to_integral_value():
        raise argparse.ArgumentTypeError(f"not a valid amount: {text}")
    return int(fen)


def format_amount(fen: int) -> str:
    return f"{fen / 100:.2f}"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="dorm-split")
    parser.add_argument("--file", type=Path, default=Path("dorm-split.json"))
    commands = parser.add_subparsers(dest="command", required=True)

    member = commands.add_parser("add-member", help="add a roommate")
    member.add_argument("name")

    expense = commands.add_parser("add-expense", help="record an expense")
    expense.add_argument("--payer", required=True)
    expense.add_argument("--amount", required=True, type=parse_amount)
    expense.add_argument("--note", default="")
    expense.add_argument("--shared-by", nargs="+")

    remove = commands.add_parser("remove-expense", help="delete an expense")
    remove.add_argument("id", type=int)

    commands.add_parser("list", help="show members and expenses")
    commands.add_parser("settle", help="show who pays whom")
    return parser


def run(args: argparse.Namespace, ledger: Ledger) -> bool:
    """Execute one command. Return True if the ledger was changed."""
    if args.command == "add-member":
        ledger.add_member(args.name)
        print(f"Added member {args.name.strip()}")
    elif args.command == "add-expense":
        expense = ledger.add_expense(args.payer, args.amount, args.note, args.shared_by)
        print(f"Added expense #{expense.id}")
    elif args.command == "remove-expense":
        ledger.remove_expense(args.id)
        print(f"Removed expense #{args.id}")
    elif args.command == "list":
        print("Members:", ", ".join(ledger.members) or "-")
        for e in ledger.expenses:
            print(
                f"#{e.id} {e.payer} paid {format_amount(e.amount)}"
                f" for {', '.join(e.shared_by)} {e.note}".rstrip()
            )
        return False
    else:
        transfers = settle(ledger)
        for debtor, creditor, amount in transfers:
            print(f"{debtor} -> {creditor}: {format_amount(amount)}")
        if not transfers:
            print("Nothing to settle")
        return False
    return True


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        ledger = load_ledger(args.file)
        if run(args, ledger):
            save_ledger(ledger, args.file)
    except (ValueError, OSError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    return 0
