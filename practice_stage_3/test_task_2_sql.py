
def test_update_product_price(db_cursor):
    db_cursor.execute("UPDATE products SET price = 11000.0 WHERE name = 'Монитор'")
    db_cursor.connection.commit()

    db_cursor.execute("SELECT price FROM products WHERE name = 'Монитор'")
    row = db_cursor.fetchone()
    assert row is not None and row[0] == 11000.0

def test_delete_product(db_cursor):
    db_cursor.execute("DELETE FROM products WHERE name = 'Наушники'")
    db_cursor.connection.commit()
    db_cursor.execute("SELECT * FROM products WHERE name = 'Наушники'")
    row =  db_cursor.fetchone()
    assert row is None