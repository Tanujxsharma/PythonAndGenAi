import sqlite3
from pathlib import Path


def filter_customers_by_domain(domain="mail.com", db_path=None):
    if db_path is None:
        db_path = Path(__file__).with_name("retail.db")

    with sqlite3.connect(db_path) as connection:
        rows = connection.execute(
            "SELECT name, email FROM customers WHERE email LIKE ?",
            (f"%{domain}",),
        ).fetchall()

    for name, email in rows:
        print(f"{name} - {email}")
    return rows

