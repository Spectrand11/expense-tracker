# Expense Tracker

A Python command-line application for recording, organizing, and reviewing daily expenses. Expense records are stored locally in a JSON file so they can be loaded when the application starts and saved when it exits.

## Features

- Add expenses with a name, amount, description, date, and category
- View all recorded expenses
- Search by expense name, category, or description
- Update or delete expenses by ID
- Review total spending, highest and lowest expenses, and the number of recorded expenses
- Save and load expense records as JSON

## Requirements

- Python 3
- No external dependencies

## Getting started

1. Make sure Python 3 is installed.
2. Open a terminal in the project directory.
3. Start the application:

```bash
python3 main.py
```

The included `saved_expenses.json` file stores the application's expense data. Changes are saved when you choose `7. Exit`.

## Menu options

1. **Add an expense** — Enter the expense name, amount, description, date, and category.
2. **View all expenses** — Display every saved expense and its ID.
3. **Search for an expense** — Find records using a name, category, or description.
4. **Update an existing expense** — Change an expense's name, amount, description, or category.
5. **Delete an expense** — Remove a saved expense by its ID.
6. **View expense analysis** — Display total spending, the highest and lowest expenses, and the expense count.
7. **Exit** — Save the current records and close the application.

When adding an expense, enter the date in `YYYY-MM-DD` format, for example `2026-12-03`. Each expense receives an ID that can be used for later updates or deletion.

## Project structure

```text
main.py                # Command-line menu and input handling
expense_functions.py   # Expense operations and analysis logic
storage.py             # JSON save/load functionality
saved_expenses.json    # Stored expense records
README.md              # Project documentation
```
