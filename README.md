# Personal Expense Tracker with CSV

A beginner-friendly Python command-line project to record daily expenses and save them permanently in a CSV file.

## Features
- Add expenses with date, category, description, and amount.
- View all saved expenses.
- Filter by category or month (`YYYY-MM`).
- Show totals for each category, grand total, and biggest single expense.
- Validate dates and amounts.
- Automatically create `expenses.csv` with the correct header if it is missing.

## Requirements
- Python 3.10 or newer.
- VS Code, IDLE, or another Python editor.
- No external packages are needed; the program uses Python's built-in `csv` and `datetime` modules.

## Project files
- `expense_tracker.py` — Python program.
- `expenses.csv` — 10 fictional sample expenses across October and November 2026.
- `README.md` — instructions.

## Run the program
Open a terminal in this folder and run:

```bash
python expense_tracker.py
```

If needed, use `python3 expense_tracker.py`.

Keep `expenses.csv` in the same folder as the Python program. New expenses are appended to this file and remain saved after the program exits.

## Main menu
```text
1. Add Expense
2. View All Expenses
3. Filter Expenses
4. Summary
5. Quit
```

## CSV format
The first row contains the required column names:

```csv
date,category,description,amount
2026-10-01,Food,Breakfast,60.00
2026-10-03,Travel,Bus fare,40.00
```

Dates use `YYYY-MM-DD`. Suggested categories are Food, Travel, Study, Bills, and Fun, but you can enter another category.

## Validation
- Dates are checked using `datetime.strptime`.
- Press Enter at the date prompt to use today's date.
- Amounts must be numeric and cannot be negative.
- Category and description cannot be empty.
- Invalid menu and filter choices display helpful messages.

## Sample data summary
The included sample data has 10 fictional entries:
- Bills: 698.00
- Food: 250.00
- Fun: 180.00
- Study: 195.00
- Travel: 290.00
- Grand total: 1,613.00
- Biggest expense: Internet (Bills), 499.00

## Testing checklist
1. View all 10 sample expenses.
2. Filter by category, such as `Food`.
3. Filter by month, such as `2026-10`.
4. Check the category totals and grand total.
5. Add a new expense.
6. Enter an invalid date and confirm the program asks again.
7. Enter a negative amount and confirm it is rejected.
8. Enter letters for the amount and confirm it asks again.
9. Quit and restart; confirm the new expense is still present.
10. Rename or move `expenses.csv`, run the program, and confirm a new CSV header is created.

## Problem fixed
On Windows, CSV files can contain unwanted blank lines if opened incorrectly. This project uses `newline=""` when reading and writing CSV files. It also creates the header row automatically if the file is missing.

## Safety note
The sample data is fictional. Do not put real bank details or sensitive financial information in this project.
