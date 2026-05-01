import sqlite3
from pathlib import Path


def retrieve_all_customers(db_path=None):
    if db_path is None:
        db_path = Path(__file__).with_name("retail.db")

    with sqlite3.connect(db_path) as connection:
        rows = connection.execute(
            "SELECT name, email FROM customers ORDER BY id"
        ).fetchall()

    for name, email in rows:
        print(f"{name} - {email}")
    return rows

