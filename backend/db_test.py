import sqlite3


def test_products():
    db = sqlite3.connect(":memory:")

    db.execute("""
        CREATE TABLE products (
            id INTEGER PRIMARY KEY,
            name TEXT,
            price INTEGER
        )
    """)

    db.execute(
        "INSERT INTO products (id, name, price) VALUES (?, ?, ?)",
        (1, "Laptop", 1000)
    )

    db.commit()

    products = db.execute(
        "SELECT * FROM products"
    ).fetchall()

    assert len(products) == 1
    assert products[0][1] == "Laptop"

    db.close()