import sqlite3
from pathlib import Path


def update_customer_email(new_email, customer_id=2, db_path=None):
    if db_path is None:
        db_path = Path(__file__).with_name("retail.db")

    with sqlite3.connect(db_path) as connection:
        connection.execute(
            "UPDATE customers SET email = ? WHERE id = ?",
            (new_email, customer_id),
        )
    print("Email updated successfully.")

