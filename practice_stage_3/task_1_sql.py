import sqlite3

conn = sqlite3.connect("practice_stage_3/warehouse.db")
cursor = conn.cursor()

cursor.execute(""" CREATE TABLE IF NOT EXISTS products(
id INTEGER PRIMARY KEY,
name TEXT,
price INTEGER,
in_stock INTEGER
)
""")

cursor.execute("DELETE FROM products")
cursor.execute("INSERT INTO products (name, in_stock, price) VALUES (?,?,?)",(
    'Ноутбук', 1, 5000.2
) )

items = [
    ('Мышь беспроводная', 1, 1200.50),
    ('Клавиатура', 1, 3500.0),
    ('блок питания', 0, 7500.0)
    ]

cursor.executemany("INSERT INTO products (name,in_stock, price) VALUES (?,?,?)",
    items
)

conn.commit()

cursor.execute("SELECT name, price FROM products WHERE in_stock = 1 and price > 5000")
data = cursor.fetchall()
print(data)
conn.close()

