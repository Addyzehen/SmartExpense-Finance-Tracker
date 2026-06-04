"""
database.py - SQLite Database Handler for SmartExpense
Author: Advet Prakash Tambe
"""

import sqlite3
import os


class Database:
    def __init__(self, db_path="data/smartexpense.db"):
        os.makedirs("data", exist_ok=True)
        self.db_path = db_path

    def get_connection(self):
        return sqlite3.connect(self.db_path)

    def initialize(self):
        """Create tables if they don't exist."""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                type        TEXT    NOT NULL CHECK(type IN ('income','expense')),
                category    TEXT    NOT NULL,
                amount      REAL    NOT NULL,
                description TEXT,
                date        TEXT    NOT NULL
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS budgets (
                id      INTEGER PRIMARY KEY AUTOINCREMENT,
                month   INTEGER NOT NULL,
                year    INTEGER NOT NULL,
                amount  REAL    NOT NULL,
                UNIQUE(month, year)
            )
        """)

        conn.commit()
        conn.close()

    def add_transaction(self, trans_type, category, amount, description, date):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO transactions (type, category, amount, description, date) VALUES (?,?,?,?,?)",
            (trans_type, category, amount, description, date)
        )
        conn.commit()
        conn.close()

    def get_transactions(self, limit=20):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, type, category, amount, description, date FROM transactions ORDER BY date DESC LIMIT ?",
            (limit,)
        )
        rows = cursor.fetchall()
        conn.close()
        return rows

    def get_monthly_summary(self, month, year):
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT COALESCE(SUM(amount),0) FROM transactions
            WHERE type='income'
            AND strftime('%m', date) = ?
            AND strftime('%Y', date) = ?
        """, (f"{month:02d}", str(year)))
        total_income = cursor.fetchone()[0]

        cursor.execute("""
            SELECT COALESCE(SUM(amount),0) FROM transactions
            WHERE type='expense'
            AND strftime('%m', date) = ?
            AND strftime('%Y', date) = ?
        """, (f"{month:02d}", str(year)))
        total_expense = cursor.fetchone()[0]

        conn.close()
        return {"total_income": total_income, "total_expense": total_expense}

    def get_category_breakdown(self, month, year):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT category, SUM(amount) as total FROM transactions
            WHERE type='expense'
            AND strftime('%m', date) = ?
            AND strftime('%Y', date) = ?
            GROUP BY category
            ORDER BY total DESC
        """, (f"{month:02d}", str(year)))
        rows = cursor.fetchall()
        conn.close()
        return rows

    def set_budget(self, month, year, amount):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO budgets (month, year, amount) VALUES (?,?,?)
            ON CONFLICT(month, year) DO UPDATE SET amount=excluded.amount
        """, (month, year, amount))
        conn.commit()
        conn.close()

    def get_budget(self, month, year):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT amount FROM budgets WHERE month=? AND year=?",
            (month, year)
        )
        row = cursor.fetchone()
        conn.close()
        return row[0] if row else None

    def search_transactions(self, keyword):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT id, type, category, amount, description, date FROM transactions
            WHERE category LIKE ? OR description LIKE ?
            ORDER BY date DESC
        """, (f"%{keyword}%", f"%{keyword}%"))
        rows = cursor.fetchall()
        conn.close()
        return rows

    def get_all_time_summary(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT COALESCE(SUM(amount),0) FROM transactions WHERE type='income'")
        income = cursor.fetchone()[0]
        cursor.execute("SELECT COALESCE(SUM(amount),0) FROM transactions WHERE type='expense'")
        expense = cursor.fetchone()[0]
        conn.close()
        return {"total_income": income, "total_expense": expense}
