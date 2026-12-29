import argparse
import csv
import json
from datetime import datetime
from pathlib import Path

DATA_FILE = Path("expenses.json")

def load_expenses():
    if not DATA_FILE.exists():
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_expenses(expenses):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(expenses, f, indent=2)

def add_expense(amount, category, note):
    expenses = load_expenses()
    entry = {
        "id": len(expenses) + 1,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "amount": round(float(amount), 2),
        "category": category.strip().lower(),
        "note": note.strip(),
    }
    expenses.append(entry)
    save_expenses(expenses)
    print(f"Added: ₹{entry['amount']} [{entry['category']}] - {entry['note']}")

def list_expenses(category=None):
    expenses = load_expenses()
    if category:
        expenses = [e for e in expenses if e["category"] == category.lower()]

    if not expenses:
        print("No expenses found.")
        return

    print(f"\n{'ID':<4} {'Date':<17} {'Category':<12} {'Amount':<10} Note")
    print("-" * 62)
    total = 0.0
    for e in expenses:
        total += e["amount"]
        print(
            f"{e['id']:<4} {e['date']:<17} {e['category']:<12} ₹{e['amount']:<9.2f} {e['note']}"
        )
    print("-" * 62)
    print(f"Total: ₹{total:.2f}\n")

def export_csv(filename="expenses_export.csv"):
    expenses = load_expenses()
    if not expenses:
        print("Nothing to export.")
        return
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["id", "date", "category", "amount", "note"])
        writer.writeheader()
        writer.writerows(expenses)
    print(f"Exported {len(expenses)} expenses to {filename}")

def main():
    parser = argparse.ArgumentParser(description="Simple CLI Expense Tracker")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_p = subparsers.add_parser("add", help="Add a new expense")
    add_p.add_argument("amount", type=float, help="Amount spent")
    add_p.add_argument("category", type=str, help="Category (e.g., food, travel, bills)")
    add_p.add_argument("-n", "--note", type=str, default="", help="Optional description")

    list_p = subparsers.add_parser("list", help="List expenses")
    list_p.add_argument("-c", "--category", type=str, help="Filter by category")

    export_p = subparsers.add_parser("export", help="Export expenses to CSV")
    export_p.add_argument("-o", "--output", type=str, default="expenses_export.csv")

    args = parser.parse_args()

    if args.command == "add":
        add_expense(args.amount, args.category, args.note)
    elif args.command == "list":
        list_expenses(args.category)
    elif args.command == "export":
        export_csv(args.output)

if __name__ == "__main__":
    main()
