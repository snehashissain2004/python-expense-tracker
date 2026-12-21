import sqlite3
import os

# Create data folder if it does not exist
os.makedirs("data", exist_ok=True)

DB_NAME = "data/expenses.db"


def create_table():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            transaction_type TEXT NOT NULL,
            category TEXT NOT NULL,
            amount REAL NOT NULL,
            description TEXT
        )
    """)

    conn.commit()
    conn.close()


def add_transaction(date, transaction_type, category, amount, description):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO transactions
        (date, transaction_type, category, amount, description)
        VALUES (?, ?, ?, ?, ?)
    """, (date, transaction_type, category, amount, description))

    conn.commit()
    conn.close()


def get_transactions():
    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, date, transaction_type, category, amount, description
        FROM transactions
        ORDER BY date DESC, id DESC
    """)

    data = cursor.fetchall()
    conn.close()

    return data


def delete_transaction(transaction_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM transactions WHERE id = ?",
        (transaction_id,)
    )

    conn.commit()
    conn.close()
