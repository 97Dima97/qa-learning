
def filter_valid_products(data: dict) -> list:
    items_in_stock = []
    for stock in data.get("items",[]):
        if stock.get("in_stock") != True:
            continue
        try:
            price = float(stock.get("price"))
        except ValueError:
            print(f'У {stock.get('title')} не верная цена')
            continue
        if price <= 0:
            print(f'Цена у товара: {stock.get('title')} сломана.')
            continue
        items_in_stock.append({"id": stock.get('id'), "title": stock.get('title'), "price": price})
    return items_in_stock

    

        

