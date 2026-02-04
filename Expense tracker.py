from datetime import datetime

def filter(categories):
    filter_category = input("Show expense for category: ").capitalize()
    if filter_category in categories:
        for v in categories[filter_category]:
            print(f"{v['date']} | {filter_category} | {v['amount']} | {v['description']}")
    else:
        print("No expense found")

def total_by_category(categories):
    for key in categories:
        total = 0
        for v in categories[key]:
            total += v['amount']
        print(f"{key}: {total:.2f}")
    total_by_expense(categories)


def total_by_expense(categories):
    grand_total = 0
    for key in categories:
        for v in categories[key]:
            grand_total += v['amount']
    print(f"Total spent: {grand_total:.2f}")




def main():
    categories = {}

    running = True

    while running:
        print("1. Add expense")
        print("2. View expense")
        print("3. View totals")
        print("4. Filter by category")
        print("5. Exit")


        choice = int(input("Enter your choice: "))

        if choice == 1:

            adding_expense = True

            #asking my questions and validation
            while adding_expense:
                print("Add expenses: ")
                amount = input("Enter amount: ")

                try:
                    if not amount.isdigit():
                        print("Please enter a number")
                        continue
                except ValueError:
                    print("You need to enter a number")
                    continue
                amount = int(amount)
                if amount <= 0:
                    print("Please enter a number greater than 0")
                    continue

                category = input("Enter category: ").capitalize()
                if not category.isalpha():
                    print("Must be a word")
                    continue
                description = input("Enter description: ")

                date_str = datetime.now().strftime("%Y-%m-%d %H:%M")

                expense = {
                    "amount": amount,
                    "description": description,
                    "date": date_str
                }

                #this add my new dict into my categories dict
                if category not in categories:

                    categories[category] = [expense]
                else:
                    categories[category].append(expense)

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
            for key, value in categories.items():
                for v in value:
                    print(f"{v['date']} | {key} | {v['amount']} | {v['description']}")

        elif choice == 3:
            total_by_category(categories)

        elif choice == 4:
            filter(categories)

        elif choice == 5:
            running = False


if __name__ == "__main__":
    main()
