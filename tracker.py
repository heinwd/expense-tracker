# Installment 6


def print_banner():
    """Print the tracker's title banner."""
    print("=" *40)
    print("\t EXPENSE TRACKER")
    print("   Know where your money goes.")
    print("=" *40)


def print_menu():
    """Print the main menu."""
    print("MAIN MENU")
    print(" [1] Add an expense")
    print(" [2] View all expenses")
    print(" [3] Show total spent")
    print(" [4] Exit\n")


def print_footer(name):
    """Say goodbye to the user and print the footer."""
    print(f"Goodbye, {name}!")
    print("-" *40)
    print("Made by: Justin Louis A. Capuno  |  Installment 6")
    print("=" *40)


def calculate_tax(subtotal, tax_percent):
    """Return the tax on the subtotal."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return a message describing how big an expense is."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def add_expense(expenses):
    """Ask for one expense and add it to the list."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    if amount <= 0:
        print("Cannot input negative or zero amounts.\n")
        return
    category = input("Category? ")
    expense = {"item": item, "amount": amount, "category": category}
    expenses.append(expense)
    print(size_message(amount) + "\n")


def show_expenses(expenses):
    """Print every expense in the list, numbered."""
    if len(expenses) == 0:
        print("  No expenses yet.\n")
        return
    number = 1
    for expense in expenses:
        print(f"  {number}. {expense['item']} ({expense['category']}):\t${expense['amount']}")
        number += 1
    print()


def show_total(expenses, tax_percent, budget):
    """Print the count, totals and budget verdict."""
    count = len(expenses)
    subtotal = 0.0
    for expense in expenses:
        subtotal += expense["amount"]

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    left = budget - total

    print("SUMMARY")
    print(f"Expense: \t\t {count}")
    print(f"Subtotal: \t\t ${subtotal:.2f}")
    print(f"Tax ({tax_percent}%): \t\t ${tax:.2f}")
    print(f"Grand total: \t\t ${total:.2f}")

    if total > budget:
        print(f"Over budget by ${total - budget:.2f}!\n")
    elif total > 0.9 * budget:
        print(f"Careful: only ${left:.2f} left.\n")
    else:
        print(f"Within budget. ${left:.2f} left.\n")


def main():
    """Run the expense tracker."""
    print_banner()

    name = input("\n What is your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))
    print(f"Welcome, {name}!\n")

    expenses = []

    while True:
        print_menu()
        choice = input("Choose 1-4: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print_footer(name)
            break
        else:
            print("Invalid choice. Please enter 1-4.\n")


main()
