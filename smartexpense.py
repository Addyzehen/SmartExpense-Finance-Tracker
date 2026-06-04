"""
SmartExpense - AI-Powered Personal Finance Tracker
Author: Advet Prakash Tambe
GitHub: github.com/Addyzehen
B.Sc. IT Final Year Project - University of Mumbai, 2026
"""

import os
import json
import csv
import datetime
import sqlite3
from database import Database
from ai_advisor import AIAdvisor
from reports import ReportGenerator
from charts import ChartGenerator


def clear():
    os.system('cls' if os.name == 'nt' else 'clear')


def print_banner():
    print("=" * 60)
    print("       💰 SMARTEXPENSE - AI Finance Tracker 💰")
    print("       By Advet Tambe | github.com/Addyzehen")
    print("=" * 60)


def print_menu():
    print("\n📋 MAIN MENU")
    print("-" * 40)
    print("  1. ➕  Add Income")
    print("  2. ➖  Add Expense")
    print("  3. 📊  View Summary")
    print("  4. 📅  View Transactions")
    print("  5. 🤖  AI Budget Advice")
    print("  6. 📈  Generate Chart Report")
    print("  7. 📤  Export to CSV")
    print("  8. 🎯  Set Monthly Budget")
    print("  9. 🔍  Search Transactions")
    print("  0. 🚪  Exit")
    print("-" * 40)


def get_categories(trans_type):
    income_cats = [
        "Salary", "Freelance", "Business", "Investment",
        "Gift", "Rental Income", "Part-time Job", "Other"
    ]
    expense_cats = [
        "Food & Dining", "Transport", "Shopping", "Entertainment",
        "Utilities", "Healthcare", "Education", "Rent",
        "Groceries", "Personal Care", "Travel", "Subscriptions",
        "EMI / Loan", "Savings", "Other"
    ]
    return income_cats if trans_type == "income" else expense_cats


def add_transaction(db, trans_type):
    clear()
    print_banner()
    label = "INCOME" if trans_type == "income" else "EXPENSE"
    print(f"\n➕ ADD {label}")
    print("-" * 40)

    categories = get_categories(trans_type)
    print("\nSelect Category:")
    for i, cat in enumerate(categories, 1):
        print(f"  {i:2}. {cat}")

    while True:
        try:
            cat_choice = int(input("\nEnter category number: "))
            if 1 <= cat_choice <= len(categories):
                category = categories[cat_choice - 1]
                break
            print("❌ Invalid choice. Try again.")
        except ValueError:
            print("❌ Please enter a number.")

    while True:
        try:
            amount = float(input(f"Enter amount (₹): "))
            if amount > 0:
                break
            print("❌ Amount must be positive.")
        except ValueError:
            print("❌ Please enter a valid number.")

    description = input("Description (optional): ").strip()
    if not description:
        description = category

    date_input = input("Date (YYYY-MM-DD) or press Enter for today: ").strip()
    if not date_input:
        date_input = datetime.date.today().strftime("%Y-%m-%d")
    else:
        try:
            datetime.datetime.strptime(date_input, "%Y-%m-%d")
        except ValueError:
            print("❌ Invalid date format. Using today.")
            date_input = datetime.date.today().strftime("%Y-%m-%d")

    db.add_transaction(trans_type, category, amount, description, date_input)
    print(f"\n✅ {label} of ₹{amount:,.2f} added successfully under '{category}'!")
    input("\nPress Enter to continue...")


def view_summary(db):
    clear()
    print_banner()
    print("\n📊 FINANCIAL SUMMARY")
    print("-" * 40)

    month = datetime.date.today().month
    year = datetime.date.today().year

    summary = db.get_monthly_summary(month, year)
    total_income = summary['total_income']
    total_expense = summary['total_expense']
    balance = total_income - total_expense
    savings_rate = (balance / total_income * 100) if total_income > 0 else 0

    print(f"\n📅 {datetime.date.today().strftime('%B %Y')} Summary")
    print(f"  💚 Total Income  : ₹{total_income:>10,.2f}")
    print(f"  🔴 Total Expense : ₹{total_expense:>10,.2f}")
    print(f"  {'💰' if balance >= 0 else '⚠️ '} Balance       : ₹{balance:>10,.2f}")
    print(f"  📈 Savings Rate  : {savings_rate:>9.1f}%")

    budget = db.get_budget(month, year)
    if budget:
        budget_used = (total_expense / budget * 100) if budget > 0 else 0
        remaining = budget - total_expense
        status = "✅ On Track" if budget_used <= 80 else ("⚠️  Warning" if budget_used <= 100 else "🚨 Over Budget!")
        print(f"\n🎯 Budget Status")
        print(f"  Monthly Budget   : ₹{budget:>10,.2f}")
        print(f"  Used             : {budget_used:>9.1f}%")
        print(f"  Remaining        : ₹{remaining:>10,.2f}")
        print(f"  Status           : {status}")

    print(f"\n📂 Expense Breakdown")
    print(f"  {'Category':<22} {'Amount':>10}   {'%':>5}")
    print(f"  {'-'*40}")
    cat_breakdown = db.get_category_breakdown(month, year)
    for cat, amt in cat_breakdown:
        pct = (amt / total_expense * 100) if total_expense > 0 else 0
        bar = "█" * int(pct / 5)
        print(f"  {cat:<22} ₹{amt:>9,.2f}   {pct:>4.1f}%  {bar}")

    input("\nPress Enter to continue...")


def view_transactions(db):
    clear()
    print_banner()
    print("\n📅 RECENT TRANSACTIONS (Last 20)")
    print("-" * 70)
    print(f"  {'Date':<12} {'Type':<10} {'Category':<20} {'Description':<18} {'Amount':>10}")
    print(f"  {'-'*68}")

    transactions = db.get_transactions(limit=20)
    if not transactions:
        print("  No transactions found.")
    else:
        for t in transactions:
            tid, ttype, cat, amt, desc, date = t
            icon = "💚" if ttype == "income" else "🔴"
            sign = "+" if ttype == "income" else "-"
            amt_str = f"{sign}₹{amt:,.2f}"
            print(f"  {date:<12} {icon} {ttype:<8} {cat:<20} {desc[:17]:<18} {amt_str:>12}")

    input("\nPress Enter to continue...")


def get_ai_advice(db):
    clear()
    print_banner()
    print("\n🤖 AI BUDGET ADVISOR")
    print("-" * 40)
    print("  Analysing your spending patterns...")
    print()

    month = datetime.date.today().month
    year = datetime.date.today().year
    summary = db.get_monthly_summary(month, year)
    cat_breakdown = db.get_category_breakdown(month, year)
    budget = db.get_budget(month, year)

    advisor = AIAdvisor()
    advice = advisor.generate_advice(summary, cat_breakdown, budget)

    print(advice)
    input("\nPress Enter to continue...")


def set_budget(db):
    clear()
    print_banner()
    print("\n🎯 SET MONTHLY BUDGET")
    print("-" * 40)

    month = datetime.date.today().month
    year = datetime.date.today().year
    current = db.get_budget(month, year)

    if current:
        print(f"  Current budget for {datetime.date.today().strftime('%B %Y')}: ₹{current:,.2f}")

    while True:
        try:
            budget = float(input("\nEnter new monthly budget (₹): "))
            if budget > 0:
                break
            print("❌ Budget must be positive.")
        except ValueError:
            print("❌ Please enter a valid number.")

    db.set_budget(month, year, budget)
    print(f"\n✅ Monthly budget set to ₹{budget:,.2f} for {datetime.date.today().strftime('%B %Y')}!")
    input("\nPress Enter to continue...")


def export_csv(db):
    clear()
    print_banner()
    print("\n📤 EXPORT TRANSACTIONS TO CSV")
    print("-" * 40)

    filename = f"reports/SmartExpense_Export_{datetime.date.today().strftime('%Y%m%d')}.csv"
    transactions = db.get_transactions(limit=1000)

    os.makedirs("reports", exist_ok=True)
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Type", "Category", "Amount (₹)", "Description", "Date"])
        for t in transactions:
            writer.writerow(t)

    print(f"\n✅ Exported {len(transactions)} transactions to '{filename}'")
    input("\nPress Enter to continue...")


def search_transactions(db):
    clear()
    print_banner()
    print("\n🔍 SEARCH TRANSACTIONS")
    print("-" * 40)

    keyword = input("Search by category or description: ").strip()
    if not keyword:
        print("❌ Please enter a search term.")
        input("\nPress Enter to continue...")
        return

    results = db.search_transactions(keyword)
    print(f"\nFound {len(results)} result(s) for '{keyword}':\n")
    print(f"  {'Date':<12} {'Type':<10} {'Category':<20} {'Description':<18} {'Amount':>10}")
    print(f"  {'-'*68}")

    for t in results:
        tid, ttype, cat, amt, desc, date = t
        icon = "💚" if ttype == "income" else "🔴"
        sign = "+" if ttype == "income" else "-"
        amt_str = f"{sign}₹{amt:,.2f}"
        print(f"  {date:<12} {icon} {ttype:<8} {cat:<20} {desc[:17]:<18} {amt_str:>12}")

    total = sum(t[3] for t in results)
    print(f"\n  Total amount in results: ₹{total:,.2f}")
    input("\nPress Enter to continue...")


def generate_chart(db):
    clear()
    print_banner()
    print("\n📈 GENERATING CHART REPORT...")
    print("-" * 40)

    month = datetime.date.today().month
    year = datetime.date.today().year
    summary = db.get_monthly_summary(month, year)
    cat_breakdown = db.get_category_breakdown(month, year)

    chart = ChartGenerator()
    filename = chart.generate_ascii_report(summary, cat_breakdown, month, year)
    print(f"\n✅ Chart report saved to '{filename}'")
    input("\nPress Enter to continue...")


def main():
    db = Database()
    db.initialize()

    while True:
        clear()
        print_banner()
        print_menu()

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_transaction(db, "income")
        elif choice == "2":
            add_transaction(db, "expense")
        elif choice == "3":
            view_summary(db)
        elif choice == "4":
            view_transactions(db)
        elif choice == "5":
            get_ai_advice(db)
        elif choice == "6":
            generate_chart(db)
        elif choice == "7":
            export_csv(db)
        elif choice == "8":
            set_budget(db)
        elif choice == "9":
            search_transactions(db)
        elif choice == "0":
            clear()
            print_banner()
            print("\n👋 Thank you for using SmartExpense!")
            print("   Stay financially smart! 💰\n")
            break
        else:
            print("❌ Invalid choice. Please try again.")
            input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
