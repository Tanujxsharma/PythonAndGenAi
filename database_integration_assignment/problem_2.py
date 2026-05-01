import sqlite3
from pathlib import Path


def add_customers(customers, db_path=None):
    if db_path is None:
        db_path = Path(__file__).with_name("retail.db")

    with sqlite3.connect(db_path) as connection:
        connection.executemany(
            "INSERT INTO customers (name, email) VALUES (?, ?)",
            customers,
        )
    print(f"{len(customers)} customer records added successfully.")

