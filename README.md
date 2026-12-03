# Expense Tracker

A simple command-line expense tracker written in Python. It lets you record daily expenses, manage existing records, and view a quick summary of your spending.

## Features

- Add an expense with a name, amount, description, date, and category
- View all recorded expenses
- Search by expense name, category, or description
- Update an expense's name, amount, description, or category
- Delete an expense by its ID
- View spending analysis, including:
  - Total amount spent
  - Highest expense
  - Lowest expense
  - Number of expenses

## Requirements

- Python 3.12 or newer

The project uses only Python's standard library and does not require external packages.

## Getting started

1. Clone or download this repository.
2. Open a terminal in the project directory.
3. Run the application:

   ```bash
   python3 main.py
   ```

   On Windows, use `python main.py` if `python3` is not available.

## Usage

Use the numbered menu to select an action:

1. Add an expense
2. View all expenses
3. Search for an expense
4. Update an existing expense
5. Delete an expense
6. View expense analysis
7. Exit

When adding an expense, enter the date in `YYYY-MM-DD` format, for example `2026-12-03`. Each expense receives an ID that can be used later for updates or deletion.

## Project structure

```text
.
├── main.py                # Command-line menu and user input handling
├── expense_functions.py   # Expense operations and analysis logic
├── storage.py             # Reserved for storage functionality
├── saved_expenses.json    # JSON storage file (currently empty)
└── README.md              # Project documentation
```

## Important note

Expenses are currently stored in memory in `expense_functions.py`. They are cleared when the program exits. The `storage.py` module and `saved_expenses.json` file are present for a future persistence feature, but they are not connected to the application yet.

## Possible improvements

- Save and load expenses using JSON or SQLite
- Validate that amounts are positive numbers
- Make searches case-insensitive
- Add confirmation and validation when updating fields
- Add automated tests
