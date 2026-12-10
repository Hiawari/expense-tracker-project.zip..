# Expense Tracker (Python)

A beginner-friendly command-line program that stores expenses as dictionaries, checks dates and amounts, totals spending by category, and writes records to `expenses.csv`.

## Requirements
- Python 3.8 or later
- No extra packages needed

## Run the program
Open a terminal in this folder and run:

```bash
python expense_tracker.py
```

If your computer uses the `python3` command, run `python3 expense_tracker.py`.

## Menu
1. **Add expense** — enter a real date in `YYYY-MM-DD` format, a category, and an amount greater than zero.
2. **View category totals** — displays spending for each category and the overall total.
3. **Save to CSV** — creates/updates `expenses.csv`.
4. **Exit** — saves the CSV and closes the program.

An existing `expenses.csv` is loaded when the program starts, allowing you to continue adding records.

## Example CSV

```csv
date,category,amount
2026-12-10,Food,120.0
2026-12-10,Travel,45.0
2026-12-11,Books,250.0
```

Open the CSV in Excel or Google Sheets.

## Validation
- Date must be a valid calendar date in `YYYY-MM-DD` format.
- Category cannot be blank.
- Amount must be numeric and greater than zero.
- Invalid entries are rejected before being added.

## Requirements checklist
- [x] Stores rows as dictionaries
- [x] Totals spending by category
- [x] Checks amount and date
- [x] Exports data to CSV

## Publish to GitHub
1. Sign in at https://github.com/.
2. Create a repository named `expense-tracker`.
3. Choose **Public** visibility.
4. Upload `expense_tracker.py` and `README.md` (and `.gitignore` if desired).
5. Open the repository URL in a private/incognito window to check that it is viewable without signing in.
6. Submit the public repository URL.

## Suggested project summary
"Built a Python expense tracker that stores expense records as dictionaries, validates dates and positive amounts, calculates category-wise spending totals, and exports all records to a CSV file."
