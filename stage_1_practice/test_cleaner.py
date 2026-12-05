from cleaner import  filter_valid_products

def test_filter_valid_products_success():
    sample_data = {
        "items": [{"id": 1, "title": "Клавиатура механическая", "price": "1000.0", "in_stock": True},
        {"id": 2, "title": "Мышь беспроводная", "price": "ytn", "in_stock": False}]
                     }
    
    result = filter_valid_products(sample_data)
    assert len(result) == 1
    assert result[0]["price"] == 1000.0

