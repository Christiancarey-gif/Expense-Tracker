from datetime import datetime
import sqlite3
import csv

conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT NOT NULL,
        category TEXT NOT NULL,
        amount REAL NOT NULL,
        description TEXT NOT NULL
    );
""")

conn.commit()
conn.close()

def add_expense(date, category, amount, description):
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO EXPENSES (date, category, amount, description)
        VALUES (?, ?, ?, ?);
        """, (date, category, amount, description))

    conn.commit()
    conn.close()

def view_expenses():
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, date, category, amount, description 
    FROM expenses;
        """)
    rows = cursor.fetchall()

    print("\nExpenses:")
    for row in rows:
        id, date, category, amount, description = row

        print(f"{id} | {date} | {category} | ${amount:.2f} | {description}")
    conn.close()

def filter_by_category():
    category = input("Show expense for category: ").lower()

    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()
    cursor.execute("""
    SELECT id, date, category, amount, description 
    FROM expenses 
    WHERE category = ?;
    """, (category,))

    rows = cursor.fetchall()

    if not rows:
        print("No expenses found")
    else:
        for row in rows:
            id, date, category, amount, description = row
            print(f"{id} | {date} | {category} | ${amount:.2f} | {description}")
    conn.close()

def total_by_category():
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT category, SUM(amount) AS total
    FROM expenses
    GROUP BY category;
                   """)
    rows = cursor.fetchall()

    for row in rows:
        category, total = row
        print(f"{category} | ${total:.2f}")
    conn.close()

def total_expenses():
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT SUM(amount)
    FROM expenses;
                   """)
    row = cursor.fetchone()

    total = row[0] if row[0] is not None else 0
    print(f"Total spent: ${total:.2f}")

    conn.close()

def delete_expense(expense_id):
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM expenses 
        WHERE id = ?;
        """, (expense_id, ))

    conn.commit()
    conn.close()

def update_expense(expense_id, amount, category, description):
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE expenses 
        SET amount = ?, category = ?, description = ?
        WHERE id = ?;
    """, (amount, category, description, expense_id))

    conn.commit()
    conn.close()

def smart_update_menu():
    expense_id = int(input("Enter the expense ID to update: "))

    print("\nWhat do you want to update?")
    print("1. Amount")
    print("2. Category")
    print("3. Description")
    print("4. All fields")
    print("5. Cancel")

    choice = input("Enter your choice: ")

    if choice == "1":
        amount = float(input("Enter new amount: "))
        conn = sqlite3.connect("expenses.db")
        cursor = conn.cursor()

        cursor.execute("""
        UPDATE expenses
        SET amount = ?
        WHERE id = ?;
        """, (amount, expense_id))

        conn.commit()
        conn.close()

        print("Amount updated. ")

    elif choice == "2":
        category = input("Enter new category: ").lower()

        conn = sqlite3.connect("expenses.db")
        cursor = conn.cursor()

        cursor.execute("""
        UPDATE expenses
        SET category = ?
        WHERE id = ?;
        """, (category, expense_id))

        conn.commit()
        conn.close()

        print("Category updated. ")

    elif choice == "3":
        description = input("Enter new description: ")
        conn = sqlite3.connect("expenses.db")
        cursor = conn.cursor()

        cursor.execute("""
        UPDATE expenses
        SET description = ?
        WHERE id = ?;
        """, (description, expense_id))

        conn.commit()
        conn.close()

        print("Description updated. ")

    elif choice == "4":
        amount = float(input("Enter new amount: "))
        category = input("Enter new category: ").lower()
        description = input("Enter new description: ")

        update_expense(expense_id, amount, category, description)
        print("Expense updated. ")

    elif choice == "5":
        print("Exiting...")
        return

    else:
        print("Please enter a valid choice")

def export_to_csv():
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, date, category, amount, description
    FROM expenses;
    """)
    rows = cursor.fetchall()

    with open('expenses.csv', 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['ID', 'Date', 'Category', 'Amount', 'Description'])

        writer.writerows(rows)
    conn.close()
    print("CSV exported successfully")

def main():

    running = True

    while running:
        print("1. Add expense")
        print("2. View expense")
        print("3. Delete expense")
        print("4. Update expense")
        print("5. View totals by category")
        print("6. View total expenses")
        print("7. Filter by category")
        print("8. Export expenses to CSV")
        print("9. Exit")


        choice = int(input("Enter your choice: "))

        if choice == 1:

            adding_expense = True

            #asking my questions and validation
            while adding_expense:
                print("Add expenses: ")
                amount = input("Enter amount: ")

                try:
                    amount = float(amount)
                except ValueError:
                    print("You need to enter a number")
                    continue

                if amount <= 0:
                    print("Please enter a number greater than 0")
                    continue

                category = input("Enter category: ").lower()
                if not category.isalpha():
                    print("Must be a word")
                    continue
                description = input("Enter description: ")

                date_str = datetime.now().strftime("%Y-%m-%d %H:%M")

                add_expense(date_str, category, amount, description)

                #leave choice 1
                while True:
                    exit_expense = input("Do you want to add another expense? yes or no: ").lower()
                    if exit_expense == "yes":
                        break
                    elif exit_expense == "no":
                        adding_expense = False
                        break
                    else:
                        print("Invalid input")
        elif choice == 2:
            view_expenses()

        elif choice == 3:
            expense_id = int(input("Enter expense id you want to delete: "))
            delete_expense(expense_id)

        elif choice == 4:
            smart_update_menu()

        elif choice == 5:
            total_by_category()

        elif choice == 6:
            total_expenses()

        elif choice == 7:
            filter_by_category()

        elif choice == 8:
            export_to_csv()

        elif choice == 9:
            running = False


if __name__ == "__main__":
    main()
