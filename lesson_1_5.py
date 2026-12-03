from dotenv import load_dotenv
import time
import os
def parse_price(raw_price: str) -> float:
    try:
        price = float(raw_price)
    except ValueError: 
        print(f"Значение '{raw_price}' должно быть числом")
        return 0.0
    if price <= 0:
        raise ValueError("Цена должна быть больше нуля")
    return price

print(parse_price('159.90'))
print(parse_price('бесплатно'))
#print(parse_price('-50'))



def timer(func):
    def wrapper():
        start = time.time()
        result = func()
        end = time.time()
        print(f"время работы функции: {round(end - start, 2)}")
        return result
    return wrapper

@timer
def check_server():
    print("Start")
    time.sleep(1)
    return "Сервер доступен"

print(check_server())

load_dotenv()
token = os.getenv("API_TOKEN")
url = os.getenv("BASE_URL")

print(token)
print(url)




    
     
