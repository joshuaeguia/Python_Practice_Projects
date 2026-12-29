# These empty lists are used to store data from other functions
all_records = []
all_expenses = []
cancelled_expenses = []

def add_expense():

    # I used try and except plus while loops to catch incorrect inputs like letters on amount, blank inputs, etc.
    try:
        expense_description = input("Enter your expense description: ")
        category = input("Enter your expense category: ")
        amount = int(input("Enter your expense amount: "))

        while (expense_description == "" or
               expense_description == " " or
               category == "" or
               category == " " or
               amount <= 0):

            print()
            print("Invalid input! Please add the correct value!")
            print()

            expense_description = input("Enter your expense description: ")
            category = input("Enter your expense category: ")
            amount = int(input("Enter your expense amount: "))

    except ValueError:
        print()
        print("Invalid input! Please add the correct amount!")

    except Exception as e:
        print(e)

    else:

    # Added these records on all_records list and also separated the amount in all_expenses list
        all_records.append(f"{expense_description} - {category} - ₱{amount}")
        all_expenses.append(amount)

        print()
        print("Expense added successfully!")
        print()

    return add_expense

def expense_history():

    print("==== EXPENSE HISTORY ====")
    print()

    from collections import defaultdict

    expense_categories = []
    totals = defaultdict(int)

    for i, record in enumerate(all_records, 1):
        print(f"{i}. {record}")

    # I converted the category as key and the amount as value from the all_records list to use as a dictionary
        category = record.split()[2]
        category_price = int(record.partition("- ₱")[2])
        category_counts = {category: category_price}
        expense_categories.append(category_counts)

    # By using defaultdict I added the total value of the same keys
    for expense in expense_categories:
        for key, value in expense.items():
            totals[key] += value

    totals = dict(totals)
    print()
    print("Expenses on every category:")

    for key, value in totals.items():
        print(f"{key}: {value}")


def total_expenses():

    print("==== TOTAL SPENDING ====")
    print()

    # Calculate the total of all expenses, also making sure to subtract the deleted expenses
    full_expenses = 0
    for expenses in all_expenses:
        full_expenses += int(expenses)

    cancelled = sum(cancelled_expenses)
    print(f"Total expenses: ₱{full_expenses - cancelled}")
    print()

    # I used lambda so I can get the most expensive transaction on the all_records list
    try:
        result = list(map(lambda x: x.split("- ₱")[1], all_records))
        result = [int(value) for value in result]
        print(f"Your most expensive transaction: {all_records[result.index(max(result))]}")

    except ValueError:
        print("No expenses found!")


def delete_expenses():

    for i, record in enumerate(all_records, 1):
        print(f"{i}. {record}")
    print()

    # After picking which number to delete on all_records list, I also appended the deleted amounts on the cancelled_expenses list. So I could subtract the deleted expenses
    # I used try and except to catch incorrect inputs, also added a feature if you want to return to main menu

    try:
        print("Pick 0 to return to main menu")
        i = int(input("Pick which number to delete: "))

        if i >= 1:
            string = all_records[i - 1]
            substring = "- ₱"
            result = string.partition(substring)[2]
            cancelled_expenses.append(int(result))

            del all_records[i - 1]
            print("Deleted successfully!")
            print()

        elif i == 0:
            return

        else:
            print()
            print("Invalid input! Pick a correct number!")

    except IndexError:
        print()
        print("Invalid input! Pick a correct number!")

    except ValueError:
        print()
        print("Invalid input! Pick a correct number!")

    except Exception as e:
        print(e)


def main():

    # Used while loops and if else to run the main menu
    while True:
        print()
        print("==== PERSONAL EXPENSE TRACKER ====")
        print()
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Total Spending")
        print("4. Delete Expenses")
        print("5. Exit")
        print()

        choice = input("Choose an option: ")
        print()

        if choice == "1":
            add_expense()
        elif choice == "2":
            expense_history()
        elif choice == "3":
            total_expenses()
        elif choice == "4":
            delete_expenses()
        elif choice == "5":
            print("Thank you for your time!")
            break
        else:
            print()
            print("Invalid option! Choose between 1 to 5")

main()