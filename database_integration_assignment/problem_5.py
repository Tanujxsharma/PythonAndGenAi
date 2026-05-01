import sqlite3
from pathlib import Path


def delete_customer(name="Riya", db_path=None):
    if db_path is None:
        db_path = Path(__file__).with_name("retail.db")

    with sqlite3.connect(db_path) as connection:
        connection.execute("DELETE FROM customers WHERE name = ?", (name,))
    print("Customer deleted successfully.")

