import sqlite3
from datetime import datetime

# Step 1: Connect to database
conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

# Step 2: Create table if not exists
cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT,
    category TEXT,
    amount REAL
)
""")
conn.commit()

# Step 3: Add Expense
def add_expense(category, amount):
    date = datetime.now().strftime("%Y-%m-%d")
    cursor.execute("INSERT INTO expenses (date, category, amount) VALUES (?, ?, ?)",
                   (date, category, amount))
    conn.commit()
    print(f"Added {amount} birr to {category}")

# Step 4: View Expenses
def view_expenses():
    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()
    for row in rows:
        print(row)

# Step 5: Summaries
def total_today():
    today = datetime.now().strftime("%Y-%m-%d")
    cursor.execute("SELECT SUM(amount) FROM expenses WHERE date = ?", (today,))
    total = cursor.fetchone()[0]
    print(f"Total spent today: {total if total else 0} birr")

def total_by_category(category):
    cursor.execute("SELECT SUM(amount) FROM expenses WHERE category = ?", (category,))
    total = cursor.fetchone()[0]
    print(f"Total spent on {category}: {total if total else 0} birr")

# Step 6: Menu
def menu():
    while True:
        print("\nExpense Tracker")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Today")
        print("4. Total by Category")
        print("5. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            cat = input("Category: ")
            amt = float(input("Amount: "))
            add_expense(cat, amt)
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_today()
        elif choice == "4":
            cat = input("Category: ")
            total_by_category(cat)
        elif choice == "5":
            break
        else:
            print("Invalid choice")

menu()
