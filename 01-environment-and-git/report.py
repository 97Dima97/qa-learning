

test_result = {
    "module": "Авторизация",
    "passed": 12,
    "failed": 1
}
total = test_result["passed"] + test_result["failed"]
print(f'Модуль: {test_result["module"]} | Всего тестов: {total} | Успешно: {test_result["passed"]}')

