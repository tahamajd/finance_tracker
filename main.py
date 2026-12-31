import csv
import os
import sys
import matplotlib.pyplot as plt

if getattr(sys, "frozen", False):
    BASE_DIR = os.path.dirname(sys.executable)
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_DIR = os.path.join(BASE_DIR, "data")

DATA_FILE = os.path.join(DATA_DIR, "transcations.csv") 
REPORT_FILE = os.path.join(DATA_DIR, "report.txt")


def main():
    create_data_folder()
    while True:
        show_menu()
        choice = input("Enter your choice (1-9):")
        if choice == "1":
            add_transaction()
        elif choice == "2":
            view_transaction()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            filter_transactions()
        elif choice == "5":
            save_report()
        elif choice == "6":
            show_bar_chart()
        elif choice == "7":
            show_pie_chart()
        elif choice == "8":
            show_line_chart()
        elif choice == "9":
            print("See you soon!")
            break
        else:
            print("Invalid choice: please try again.")

def create_data_folder():
    os.makedirs(DATA_DIR, exist_ok=True)


def show_menu():
    """Display the main menu."""
    print("\n===== Personal Finance Tracker =====")
    print("1. Add a transaction")
    print("2. View all transaction")
    print("3. Show summary")
    print("4. Filter transactions")
    print("5. Save report")
    print("6. Bar chart")
    print("7. Pie chart")
    print("8. Line chart")
    print("9. Exit")

def add_transaction():
    """Get transaction details from user and save to file."""
    t_type = input("Type (income/expense): ").strip().lower()
    if t_type not in ("income", "expense"):
        print("Invalid type. Please enter 'income' or 'expense'.")
        return

    try:
        amount = float(input("Amount: "))
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return

    category = input("Category (e.g., food, salary, transport): ").strip()
    date = input("Date (YYYY-MM-DD): ").strip()

    transaction = {
        "type" : t_type,
        "amount" : amount,
        "category" : category,
        "date" : date
    }

    save_transaction(transaction)
    print("Transaction saved successfully!")

def save_transaction(transaction):
    """Append a transaction to the csv file."""
    file_exists = os.path.isfile(DATA_FILE)

    with open(DATA_FILE, mode="a", newline="", encoding="UTF-8") as fhand:
        writer = csv.writer(fhand)
        if not file_exists:
            writer.writerow(["type", "amount", "category", "date"])
        writer.writerow([
            transaction["type"],
            transaction["amount"],
            transaction["category"],
            transaction["date"]
        ])



def view_transaction():
    """Read and display all transactions from the CSV file."""
    if not os.path.isfile(DATA_FILE):
        print("No transactions found. Add one first")
        return

    with open(DATA_FILE, mode="r", encoding="UTF-8") as fhand:
        reader = csv.reader(fhand)
        header = next(reader)
        rows = list(reader)

    if not rows:
        print("No transactions to show.")
        return

    print("\n",f"{'----- All Transactions -----':^64}")
    print()
    print(f"{"Type":^15} {"Amount":^15} {"Category":^15} {"Date":^15}")
    print("-" * 64)
    for row in rows:
        print(f"{row[0]:^15} {row[1]:^15} {row[2]:^15} {row[3]:^15}")

def load_transactions():
    """Load all transactions from the CSV file as a list of dictionaries"""
    #[{"type": "income", "amount" : 30000000, "category" : "salary", "date" : "1405-09-01"},{}]
    if not os.path.isfile(DATA_FILE):
        return []

    transactions = []
    with open(DATA_FILE, mode="r", encoding="UTF-8") as fhand:
        reader = csv.DictReader(fhand)
        for row in reader:
            row["amount"] = float(row["amount"])
            transactions.append(row)
    return transactions


def group_by_month(transactions):
    """Group transactions by month."""
    monthly = {} #{"1405-01":{"income": 35000000, "expense":24000000}, "02":{"income": 30000000, "expense":22000000}, "02"}

    for t in transactions:
        month_key = t["date"][:7]      #t["date"] = "1405-02-23"

        if month_key not in monthly:
            monthly[month_key] = {
                "income" : 0,
                "expense" : 0
            }

        if t["type"] == "income":
            monthly[month_key]["income"] =  monthly[month_key]["income"] + t["amount"]
        else:
            monthly[month_key]["expense"] = monthly[month_key]["expense"] + t["amount"]

    return monthly




def show_summary():
    """Display total income and total expense."""
    transactions = load_transactions()
    if not transactions:
        print("No transactions to summarize.")
        return

    total_income = sum(t["amount"] for t in transactions if t["type"] == "income")
    # income_list = []
    # for t in transactions:
    #     if t["type"] == "income":
    #         income_list.append(t["amount"])
    # total_income = sum(income_list)
    total_expense = sum(t["amount"] for t in transactions if t["type"]== "expense")

    print("\n===== Financial Summary =====")
    print(f"Total Income =  {total_income:.2f}")
    print(f"Total Expense = {total_expense:.2f}")
    print(f"Net Balance =   {total_income - total_expense:.2f}")

def filter_transactions():
    """Filter and display transactions based on user criteria."""
    transactions = load_transactions()
    if not transactions:
        print("No tansactions to filter.")
        return

    print("\nFilter by:")
    print("1. Type (income/expense)")
    print("2. Category")
    print("3. Date tange")
    choice = input("Enter filter choice (1-3): ")

    if choice == "1":
        t_type = input("Enter type (income/expense): ").strip().lower()
        filtered = list(filter(lambda t: t["type"] == t_type, transactions))
    elif choice == "2":
        category = input("Enter category: ").strip().lower()
        filtered = list(filter(lambda t: t["category"] == category, transactions))
    elif choice == "3":
        start = input("Start date (YYYY-MM-DD): ").strip()
        end = input("End date (YYYY-MM-DD): ").strip()
        filtered = list(filter(lambda t: start <= t["date"] <= end, transactions))
    else:
        print("Invalid filter choice.")
        return

    if not filtered:
        print("No matching transactions found.")
    else:
        print("\n", f"{"----- Filtered Transactions ({len(filtered)} found)":^64}")
        print()
        print(f"{"Type":^15} {"Amount":^15} {"Category":^15} {"Date":^15}")
        print("-" * 64)
        for t in filtered:
            print(f"{t["type"]:^15} {t["amount"]:^15} {t["category"]:^15} {t["date"]:^15}")



def save_report():
    """Generate a text report and save it into a file."""
    transactions = load_transactions()
    if not transactions:
        print("No tansactions to report.")
        return

    total_income = sum(t["amount"] for t in transactions if t["type"] == "income")
    total_expense = sum(t["amount"] for t in transactions if t["type"]== "expense")

    with open(REPORT_FILE, "w", encoding="UTF-8") as fhand:
        fhand.write("===== Finance Report =====\n")
        fhand.write(f"Total Income = {total_income:.2f}\n")
        fhand.write(f"Total Expense = {total_expense:.2f}\n")
        fhand.write(f"Net Balance = {total_income - total_expense:.2f}\n\n")
        fhand.write(f"{"Type":^15} {"Amount":^15} {"Category":^15} {"Date":^15}\n")
        fhand.write("-" * 64 + "\n")
        for t in transactions:
            fhand.write(f"{t["type"]:^15} {t["amount"]:^15} {t["category"]:^15} {t["date"]:^15}\n")

    print(f"Report saved to {REPORT_FILE}")


def show_bar_chart():
    """Display a barchart comparing total income and total expense."""
    transactions = load_transactions()
    if not transactions:
        print("No transactions to chart!")
        return

    total_income = sum(t["amount"] for t in transactions if t["type"] == "income")
    total_expense = sum(t["amount"] for t in transactions if t["type"]== "expense")

    labels = ["Income", "Expense"]
    values = [total_income, total_expense]
    colors = ["#be4bdb", "#22b8cf"]

    plt.figure(figsize=(12, 8))
    plt.bar(labels, values, color=colors)
    plt.title("Total Income vs Total Expense")
    plt.ylabel("Amount")
    plt.xlabel("Type")
    plt.show()

def show_pie_chart():
    """Display a pie chart  of expense by category."""
    transactions = load_transactions()
    if not transactions:
        print("No transactions to pie chart!")
        return

    categories = {}
    for t in transactions: #t={"type":"expense", "amount":20000000, "category": "rent", "date": "1405-09-03"}
        if t["type"] == "expense":
            cat = t["category"].capitalize()
            categories[cat] = categories.get(cat, 0) + t["amount"]

    if not categories:
        print("No expense recorded!")
        return

    labels = list(categories.keys()) # ["Food", "Rent"]
    sizes = list(categories.values()) # [15000000, 20000000]

    plt.figure()
    plt.pie(sizes, labels=labels, autopct="%1.1f%%", startangle=90 )
    plt.title("Expenses by Category")
    plt.axis("equal")
    plt.show()


def show_line_chart():
    """Display monthly income and expense trends."""

    transactions = load_transactions()

    if not transactions:
        print("No transactions to line chart!")
        return

    monthly = group_by_month(transactions)

    months = sorted(monthly.keys())

    income_values = [
        monthly[month_key]["income"] for month_key in months
    ]

    expense_values = [
        monthly[month_key]["expense"] for month_key in months
    ]

    plt.figure()

    plt.plot(
        months,
        income_values,
        marker="o",
        label="Income",
        color="green"
    )

    plt.plot(
        months,
        expense_values,
        marker="s",
        label="expense",
        color="red"
    )

    plt.show()

if __name__ == "__main__":
    main()