import pytest
import sqlite3


@pytest.fixture
def db_cursor():
  conn = sqlite3.connect("practice_stage_3/warehouse.db")
  cursor = conn.cursor()
  cursor.execute("DELETE FROM products")
  cursor.executemany("INSERT INTO products (name, in_stock, price) VALUES (?,?,?)",[
    ('Наушники', 1, 3000.2),
    ('Монитор', 1, 12000.0)
  ])
  conn.commit()
  yield cursor
  conn.close()

@pytest.fixture
def shop_cursor():
  conn = sqlite3.connect("practice_stage_3/warehouse.db")
  cursor = conn.cursor()
  cursor.execute("""CREATE TABLE IF NOT EXISTS customers(
   id INTEGER PRIMARY KEY,
   name TEXT )
  """)
  cursor.execute("""CREATE TABLE IF NOT EXISTS orders(
    id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    item TEXT )
    """)
  cursor.execute("DELETE FROM orders")
  cursor.execute("DELETE FROM customers")
  cursor.executemany("INSERT INTO customers (id, name) VALUES (?,?)",[
    ('1', "Алексей",),
    ('2', "Мария",)
  ])
  cursor.executemany("INSERT INTO orders (customer_id, item) VALUES (?,?)",[
      (1, "Ноутбук"),
      (1, "Рюкзак"),
      (2, "Смартфон")
    ])
  conn.commit()
  yield cursor
  conn.close()

@pytest.fixture
def library_cursor():
    conn = sqlite3.connect("practice_stage_3/library.db")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS authors (id INTEGER PRIMARY KEY, name TEXT)")
    cursor.execute("CREATE TABLE IF NOT EXISTS books (id INTEGER PRIMARY KEY, author_id INTEGER, title TEXT)")
    cursor.execute("DELETE FROM books")
    cursor.execute("DELETE FROM authors")
    cursor.executemany("INSERT INTO authors (id, name) VALUES (?,?)",[
        (1, "Пушкин",),
        (2, "Лермонтов",)
      ])
    cursor.executemany("INSERT INTO books (author_id, title) VALUES (?,?)",[
            (1, 'Евгений Онегин'),
            (1, 'Капитанская дочка'),
            (2,'Герой нашего времени')
          ])
    conn.commit()
    yield cursor
    conn.close()

@pytest.fixture
def users_db():
      conn = sqlite3.connect("practice_stage_3/cache.db")
      cursor = conn.cursor()
      cursor.execute("""
      CREATE TABLE IF NOT EXISTS users_cache (
      id INTEGER PRIMARY KEY,
      name TEXT,
      email TEXT)
""")
      cursor.execute("DELETE FROM users_cache")
      conn.commit()
      yield cursor
      conn.close()


