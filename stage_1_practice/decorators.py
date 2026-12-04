import time

def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"время работы функции: {round(end - start, 2)}")
        return result
    return wrapper