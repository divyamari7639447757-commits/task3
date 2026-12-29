import csv
from datetime import datetime, date
from collections import defaultdict

FILE = "expenses.csv"
FIELDS = ["date", "category", "description", "amount"]
CATEGORIES = ["Food", "Travel", "Study", "Bills", "Fun"]


def ensure_file():
    try:
        with open(FILE, "r", newline="", encoding="utf-8"):
            pass
    except FileNotFoundError:
        with open(FILE, "w", newline="", encoding="utf-8") as f:
            csv.DictWriter(f, fieldnames=FIELDS).writeheader()


def load_expenses():
    ensure_file()
    try:
        with open(FILE, "r", newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f))
    except (OSError, csv.Error) as error:
        print("Could not read file:", error)
        return []


def save_expense(row):
    ensure_file()
    try:
        with open(FILE, "a", newline="", encoding="utf-8") as f:
            csv.DictWriter(f, fieldnames=FIELDS).writerow(row)
        return True
    except (OSError, csv.Error) as error:
        print("Could not save expense:", error)
        return False


def read_date():
    while True:
        value = input("Date (YYYY-MM-DD, Enter for today): ").strip()
        if not value:
            return date.today().isoformat()
        try:
            return datetime.strptime(value, "%Y-%m-%d").strftime("%Y-%m-%d")
        except ValueError:
            print("Invalid date. Example: 2026-12-29")


def read_amount():
    while True:
        try:
            amount = float(input("Amount: ").strip())
            if amount < 0:
                print("Amount cannot be negative.")
                continue
            return amount
        except ValueError:
            print("Enter a valid number, for example 120 or 120.50.")


def add_expense():
    print("Suggested categories:", ", ".join(CATEGORIES))
    expense_date = read_date()

    while True:
        category = input("Category: ").strip()
        if category:
            break
        print("Category cannot be empty.")

    while True:
        description = input("Description: ").strip()
        if description:
            break
        print("Description cannot be empty.")

    amount = read_amount()
    row = {
        "date": expense_date,
        "category": category.title(),
        "description": description,
        "amount": f"{amount:.2f}"
    }
    if save_expense(row):
        print("Expense saved successfully!")


def display_expenses(rows):
    if not rows:
        print("No expenses found.")
        return
    print(f"\n{'Date':<12} {'Category':<14} {'Description':<25} {'Amount':>12}")
    print("-" * 67)
    for row in rows:
        print(f"{row['date']:<12} {row['category'][:14]:<14} "
              f"{row['description'][:25]:<25} {row['amount']:>12}")


def view_all():
    print("\n--- All Expenses ---")
    display_expenses(load_expenses())


def filter_expenses():
    rows = load_expenses()
    if not rows:
        print("No expenses available to filter.")
        return

    print("\n1. Filter by category")
    print("2. Filter by month (YYYY-MM)")
    choice = input("Choose a filter: ").strip()

    if choice == "1":
        category = input("Enter category: ").strip().casefold()
        result = [r for r in rows if r["category"].casefold() == category]
    elif choice == "2":
        while True:
            month = input("Enter month (YYYY-MM): ").strip()
            try:
                datetime.strptime(month, "%Y-%m")
                break
            except ValueError:
                print("Enter month in YYYY-MM format, for example 2026-12.")
        result = [r for r in rows if r["date"][:7] == month]
    else:
        print("Invalid filter choice.")
        return

    print("\n--- Filter Results ---")
    display_expenses(result)


def totals_by_category(rows):
    totals = defaultdict(float)
    for row in rows:
        try:
            totals[row["category"]] += float(row["amount"])
        except (ValueError, KeyError):
            continue
    return dict(totals)


def show_summary():
    rows = load_expenses()
    if not rows:
        print("No expenses available for a summary.")
        return

    totals = totals_by_category(rows)
    print("\n--- Expense Summary ---")
    for category, amount in sorted(totals.items()):
        print(f"{category:<18} {amount:>10.2f}")

    grand_total = sum(totals.values())
    print("-" * 30)
    print(f"{'Grand Total':<18} {grand_total:>10.2f}")

    valid = []
    for row in rows:
        try:
            valid.append((float(row["amount"]), row))
        except (ValueError, KeyError):
            continue
    if valid:
        amount, row = max(valid, key=lambda item: item[0])
        print("\nBiggest single expense:")
        print(f"{row['date']} | {row['category']} | {row['description']} | {amount:.2f}")


def main():
    ensure_file()
    while True:
        print("\n===== Personal Expense Tracker =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Summary")
        print("5. Quit")
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_all()
        elif choice == "3":
            filter_expenses()
        elif choice == "4":
            show_summary()
        elif choice == "5":
            print("Your expenses are saved in expenses.csv. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1 to 5.")


if __name__ == "__main__":
    main()
