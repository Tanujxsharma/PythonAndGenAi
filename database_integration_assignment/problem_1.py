import sqlite3
from pathlib import Path


def create_customer_database(db_path=None):
    if db_path is None:
        db_path = Path(__file__).with_name("retail.db")

    with sqlite3.connect(db_path) as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS customers (
                id INTEGER PRIMARY KEY,
                name TEXT,
                email TEXT
            )
            """
        )
    print("Customers table created successfully.")
    return str(db_path)

