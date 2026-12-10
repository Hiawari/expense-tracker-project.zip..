"""Expense tracker: validate entries, total by category, and export CSV."""
import csv
from datetime import datetime
from pathlib import Path

CSV_FILE = Path("expenses.csv")
DATE_FORMAT = "%Y-%m-%d"


def validate_date(date_text):
    try:
        datetime.strptime(date_text, DATE_FORMAT)
        return True
    except ValueError:
        return False


def validate_amount(amount_text):
    try:
        amount = float(amount_text)
        return amount if amount > 0 else None
    except ValueError:
        return None


def add_expense(expenses):
    date_text = input("Date (YYYY-MM-DD): ").strip()
    if not validate_date(date_text):
        print("Invalid date. Use a real date in YYYY-MM-DD format.")
        return

    category = input("Category: ").strip()
    if not category:
        print("Category cannot be empty.")
        return

    amount = validate_amount(input("Amount: ").strip())
    if amount is None:
        print("Invalid amount. Enter a number greater than zero.")
        return

    expenses.append({
        "date": date_text,
        "category": category.title(),
        "amount": amount,
    })
    print("Expense added successfully.")


def show_category_totals(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return

    totals = {}
    for expense in expenses:
        category = expense["category"]
        totals[category] = totals.get(category, 0) + expense["amount"]

    print("\\nSpending by category")
    for category, total in sorted(totals.items()):
        print(f"{category}: {total:.2f}")
    print(f"Overall total: {sum(totals.values()):.2f}")


def save_to_csv(expenses, filename=CSV_FILE):
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["date", "category", "amount"])
        writer.writeheader()
        writer.writerows(expenses)
    print(f"Saved {len(expenses)} expense(s) to {filename}.")


def load_from_csv(filename=CSV_FILE):
    if not Path(filename).exists():
        return []
    expenses = []
    with open(filename, "r", newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            amount = validate_amount(row.get("amount", ""))
            date_text = row.get("date", "")
            category = row.get("category", "").strip()
            if amount is not None and validate_date(date_text) and category:
                expenses.append({
                    "date": date_text,
                    "category": category,
                    "amount": amount,
                })
    return expenses


def main():
    expenses = load_from_csv()
    print("=== EXPENSE TRACKER ===")
    while True:
        print("\\n1. Add expense")
        print("2. View category totals")
        print("3. Save to CSV")
        print("4. Exit")
        choice = input("Choose (1-4): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_category_totals(expenses)
        elif choice == "3":
            save_to_csv(expenses)
        elif choice == "4":
            save_to_csv(expenses)
            print("Goodbye!")
            break
        else:
            print("Choose a valid option from 1 to 4.")


if __name__ == "__main__":
    main()
