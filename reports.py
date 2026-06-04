"""
reports.py - Report Generator for SmartExpense
Author: Advet Prakash Tambe
"""

import datetime
import os


class ReportGenerator:

    def generate_monthly_report(self, db, month, year):
        os.makedirs("reports", exist_ok=True)
        month_name = datetime.date(year, month, 1).strftime("%B %Y")
        filename = f"reports/SmartExpense_Report_{year}_{month:02d}.txt"

        summary = db.get_monthly_summary(month, year)
        cat_breakdown = db.get_category_breakdown(month, year)
        budget = db.get_budget(month, year)
        transactions = db.get_transactions(limit=200)

        total_income = summary["total_income"]
        total_expense = summary["total_expense"]
        balance = total_income - total_expense

        lines = []
        lines.append("=" * 60)
        lines.append("         SMARTEXPENSE — MONTHLY FINANCIAL REPORT")
        lines.append(f"         Period: {month_name}")
        lines.append("=" * 60)

        lines.append(f"\n📊 SUMMARY")
        lines.append(f"  Total Income   : ₹{total_income:>12,.2f}")
        lines.append(f"  Total Expense  : ₹{total_expense:>12,.2f}")
        lines.append(f"  Net Balance    : ₹{balance:>12,.2f}")
        lines.append(f"  Savings Rate   : {(balance/total_income*100) if total_income else 0:>11.1f}%")

        if budget:
            used = (total_expense / budget * 100) if budget > 0 else 0
            lines.append(f"\n🎯 BUDGET")
            lines.append(f"  Monthly Budget : ₹{budget:>12,.2f}")
            lines.append(f"  Used           : {used:>11.1f}%")
            lines.append(f"  Remaining      : ₹{budget - total_expense:>12,.2f}")

        lines.append(f"\n📂 CATEGORY BREAKDOWN")
        lines.append(f"  {'Category':<22} {'Amount':>12}   {'% of Income':>11}")
        lines.append(f"  {'-'*50}")
        for cat, amt in cat_breakdown:
            pct = (amt / total_income * 100) if total_income else 0
            lines.append(f"  {cat:<22} ₹{amt:>11,.2f}   {pct:>10.1f}%")

        lines.append(f"\n📋 ALL TRANSACTIONS")
        lines.append(f"  {'Date':<12} {'Type':<10} {'Category':<20} {'Amount':>12}")
        lines.append(f"  {'-'*56}")
        month_trans = [t for t in transactions
                       if t[5].startswith(f"{year}-{month:02d}")]
        for t in month_trans:
            tid, ttype, cat, amt, desc, date = t
            sign = "+" if ttype == "income" else "-"
            lines.append(f"  {date:<12} {ttype:<10} {cat:<20} {sign}₹{amt:>10,.2f}")

        lines.append("\n" + "=" * 60)
        lines.append(f"  Report generated: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')}")
        lines.append(f"  SmartExpense | github.com/Addyzehen")
        lines.append("=" * 60)

        content = "\n".join(lines)
        with open(filename, "w", encoding="utf-8") as f:
            f.write(content)

        return filename, content
