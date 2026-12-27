

def test_get_customer_orders(shop_cursor):
    shop_cursor.execute("""
    SELECT customers.name, orders.item
    FROM customers
    INNER JOIN orders
    ON customers.id = orders.customer_id
    WHERE customers.name = 'Алексей'
    """)
    rows = shop_cursor.fetchall()
    assert len(rows) == 2
    assert ('Алексей', 'Ноутбук') in rows and ('Алексей', 'Рюкзак') in rows

