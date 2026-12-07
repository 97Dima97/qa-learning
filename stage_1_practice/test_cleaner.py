from cleaner import  filter_valid_products

def test_filter_valid_products_success():
    sample_data = {
        "items": [{"id": 1, "title": "Клавиатура механическая", "price": "1000.0", "in_stock": True},
        {"id": 2, "title": "Мышь беспроводная", "price": "ytn", "in_stock": False}]
                     }
    result = filter_valid_products(sample_data)
    assert len(result) == 1
    assert result[0]["price"] == 1000.0

def test_filter_valid_products_empty_list():
    empty_data = {"items": []}
    result = filter_valid_products(empty_data)
    assert result == []

def test_filter_valid_products_negative_price():
    invalid_data = {"items": [{"id": 4, "title": "Коврик для мыши", "price": "-350", "in_stock": True}]}
    result = filter_valid_products(invalid_data)
    assert result == []
   


