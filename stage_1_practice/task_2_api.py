import os
import  time
from dotenv import load_dotenv
from decorators import timer

load_dotenv()

@timer
def fetch_user_profile(token: str) -> dict:
    valid_token = os.getenv("SECRET_KEY")
    time.sleep(0.5)
    if token != valid_token or token == None:
     raise PermissionError("Доступ запрещён: неверный токен!")
    return ({"status": 200, "user": "Admin", "access": "granted"})
    
print(fetch_user_profile(os.getenv("SECRET_KEY")))


    



