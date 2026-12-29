# cli-expense-tracker
A lightweight Python command-line expense tracker
A zero-dependency command-line expense tracker built with Python. Log daily expenses, filter by category, view automatic totals, and export records to CSV.

## Features
- Add expenses with amount, category, and notes
- View formatted expense tables with totals
- Filter expenses by category
- Export data to CSV for spreadsheets

## How to Run
```bash
# Add an expense
python3 expense.py add 250 food -n "Lunch"
python3 expense.py add 120 travel -n "Metro card"

# View all expenses
python3 expense.py list

# Filter by category
python3 expense.py list -c food

# Export to CSV
python3 expense.py export
