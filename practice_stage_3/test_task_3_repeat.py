

def test_get_author_books(library_cursor):
    library_cursor.execute("""
    SELECT authors.name, books.title
    FROM authors
    INNER JOIN books ON authors.id = books.author_id
    WHERE authors.name = 'Пушкин'
    """)
    rows = library_cursor.fetchall()
    assert len(rows) == 2
    assert ('Пушкин', 'Евгений Онегин') in rows and  ('Пушкин', 'Капитанская дочка') in rows