# Installment 7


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
    print("Made by: Justin Louis A. Capuno  |  Installment 7")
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


def ask_number(prompt):
    """Ask until the user types a number. Return it as a float."""
    while True:
        answer = input(prompt)
        try:
            return float(answer.strip())
        except ValueError:
            print("  Please enter a number, e.g. 4.50")


def load_expenses():
    """Read expenses.csv and return the saved expenses as a list."""
    expenses = []
    try:
        with open("expenses.csv", "r") as file:
            for line in file:
                line = line.strip()
                if line == "":
                    continue
                parts = line.split(",")
                expense = {"item": parts[0], "amount": float(parts[1]), "category": parts[2]}
                expenses.append(expense)
        print(f"Loaded {len(expenses)} saved expenses.")
    except FileNotFoundError:
        print("No saved expenses yet.")
    return expenses


def save_expenses(expenses):
    """Write every expense to expenses.csv, replacing the old file."""
    with open("expenses.csv", "w") as file:
        for expense in expenses:
            file.write(f"{expense['item']},{expense['amount']},{expense['category']}\n")


def add_expense(expenses):
    """Ask for one expense, add it to the list and save the list."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    if amount <= 0:
        print("  Cannot input negative or zero amounts.\n")
        return
    category = input("Category? ").strip().lower()
    expense = {"item": item, "amount": amount, "category": category}
    expenses.append(expense)
    print("  " + size_message(amount) + "\n")
    save_expenses(expenses)


def show_expenses(expenses):
    """Print every expense in the list, numbered."""
    if len(expenses) == 0:
        print("  No expenses yet.\n")
        return
    number = 1
    for expense in expenses:
        print(f"  {number}. {expense['item']} ({expense['category']}):\t${expense['amount']:.2f}")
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

    print(f"  Expenses:\t{count}")
    print(f"  Subtotal:\t${subtotal:.2f}")
    print(f"  Tax ({tax_percent}%):\t${tax:.2f}")
    print(f"  Grand total:\t${total:.2f}")

    if total > budget:
        print(f"  Over budget by ${total - budget:.2f}!\n")
    elif total > 0.9 * budget:
        print(f"  Careful: only ${left:.2f} left.\n")
    else:
        print(f"  Within budget. ${left:.2f} left.\n")


def main():
    """Run the expense tracker."""
    print_banner()
    expenses = load_expenses()

    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")
    print(f"Welcome, {name}!\n")

    while True:
        print_menu()
        choice = input("Choose 1-4: ").strip()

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
            print("  Please choose 1, 2, 3 or 4.\n")


main()
