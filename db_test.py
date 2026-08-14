import sqlite3
db = sqlite3.connect("shopsphere.db")

#db.execute("ALTER TABLE products ADD COLUMN description TEXT")

db.execute("INSERT INTO users (id, username, email) VALUES (?, ?, ?)", (1, "Rahu", "raghul@example.com"))
db.commit()

#products = db.execute("SELECT * FROM products").fetchall()

users = db.execute("SELECT * FROM users").fetchall()
print(users)

db.close()