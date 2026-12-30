# dorm-split

A command-line tool for roommates who share dormitory expenses. Record who
paid for what, and it tells you who has to pay whom.

## Features

- Add roommates
- Record expenses, shared by everyone or only some members
- List and remove expenses
- Calculate the transfers that settle all debts
- Data is stored in a local JSON file

## Requirements

Python 3.14 and [uv](https://docs.astral.sh/uv/).

## Installation

```
git clone https://github.com/Anjing123888/dorm-split
cd dorm-split
uv sync
```

To install it as a package, run `uv build` and then install the wheel from
`dist/` into a virtual environment.

## Usage

```
uv run dorm-split add-member Bat
uv run dorm-split add-member Saraa
uv run dorm-split add-expense --payer Bat --amount 100 --note food
uv run dorm-split list
uv run dorm-split settle
```

The last command prints `Saraa -> Bat: 50.00`.

Other commands:

```
uv run dorm-split add-expense --payer Bat --amount 30 --shared-by Saraa
uv run dorm-split remove-expense 1
uv run dorm-split --file room.json list
```

Data is saved in `dorm-split.json` in the current directory unless `--file`
is given.

## Development

```
uv run pytest -q
uv run ruff check .
uv run ruff format --check .
```

## License

MIT, see [LICENSE](LICENSE).
