# Expense Tracker

A command-line expense tracker built with Python. Log daily spending, organise transactions by category, search and update records, and view a quick summary of where your money is going.

![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)
![Tests](https://github.com/Spectrand11/expense-tracker/actions/workflows/tests.yml/badge.svg)
![License](https://img.shields.io/badge/License-MIT-green)

---

## Overview

Expense Tracker is a terminal application for recording and managing personal expenses. It was built as part of my journey from Python fundamentals to writing structured, tested programs.

The goal of this project is not just to make something that works, but to practise the habits behind maintainable software: separating concerns, validating input, handling errors, and writing tests around real behaviour.

> **Project status:** Expenses are stored in memory for the current session. JSON persistence is the next planned feature.

---

## Features

- **Add expenses** — record a name, amount, description, date, and category
- **View all expenses** — display every saved record
- **Search expenses** — find entries by name, category, or description
- **Update expenses** — change the name, amount, description, or category
- **Delete expenses** — remove a record with a confirmation step
- **Expense analysis** — see the total, highest, lowest, and number of expenses
- **Input validation** — guard against invalid menu choices, amounts, and dates

---

## Demo

```text
>>>>>>EXPENSE TRACKER<<<<<<
>>>>>>TRACK YOUR DAILY EXPENSES USING THIS PROGRAM<<<<<<<
1. Add an expense
2. View all expenses
3. Search for an expense
4. Update an existing expense
5. Delete an expense
6. View expense analysis
7. Exit
Select an option from the menu(1-7):
```

---

## Tech Stack

- **Language:** Python 3.12+
- **Dependencies:** Python standard library only
- **Testing:** pytest
- **CI:** GitHub Actions

---

## Project Structure

```text
expense-tracker/
├── .github/
│   └── workflows/
│       └── tests.yml
├── tests/
│   └── test_expense_functions.py
├── .gitignore
├── LICENSE
├── README.md
├── expense_functions.py
├── main.py
└── requirements-dev.txt
```

- `main.py` — command-line interface and program loop
- `expense_functions.py` — core operations (add, view, search, update, delete, analyse)
- `tests/` — automated tests for the core operations
- `.github/workflows/tests.yml` — runs the test suite on every push and pull request

---

## Getting Started

### Prerequisites

- Python 3.12 or newer

Check your version:

```bash
python3 --version
```

### Installation

```bash
git clone https://github.com/Spectrand11/expense-tracker.git
cd expense-tracker
```

No runtime dependencies are required.

### Run the app

```bash
python3 main.py
```

---

## Usage

1. Choose an option from the menu.
2. Follow the prompts to add, view, search, update, or delete an expense.
3. Use **View expense analysis** to see a summary of your spending.
4. Choose **Exit** to close the program.

Dates are entered in `YYYY-MM-DD` format.

---

## Testing

Install the development dependencies and run the test suite:

```bash
python3 -m pip install -r requirements-dev.txt
python3 -m pytest -q
```

The tests cover adding, viewing, searching, updating, deleting, and analysing expenses.

---

## Design Notes

- **Separation of concerns:** the user interface lives in `main.py`, while the expense logic lives in `expense_functions.py`.
- **Defensive input handling:** menu choices, amounts, and dates are validated so invalid input does not crash the program.
- **Simple data model:** each expense is a dictionary with a stable set of fields (`id`, `name`, `amount`, `description`, `category`, `date`).
- **Tests first, refactor later:** the current code is covered by tests before it is restructured further.

---

## Roadmap

- [ ] Persist expenses to a JSON file so data survives between sessions
- [ ] Make search case-insensitive
- [ ] Add monthly and category-based reports
- [ ] Expand tests to cover CLI flows
- [ ] Refactor into a small package with type hints and docstrings

---

## What I Practised

This project helped me work with:

- Functions, lists, and dictionaries
- Loops and control flow
- Exception handling with `try` / `except`
- Input validation and date parsing
- Modular program design
- Git and GitHub for version control
- Writing automated tests and running them in CI

---

## Author

**Ibrahim Popoola**

- GitHub: [@Spectrand11](https://github.com/Spectrand11)
- Profile: [github.com/Spectrand11](https://github.com/Spectrand11)

---

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
