import json
from cleaner import filter_valid_products

with open("raw_products.json", "r", encoding="utf-8") as file:
    data = json.load(file)

result = filter_valid_products(data)
print(result)

with open("clean_products.json", "w", encoding="utf-8") as file:
 json.dump(result, file, ensure_ascii=False, indent=4)
