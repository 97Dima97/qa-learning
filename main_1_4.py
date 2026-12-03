import json
from validator import get_active_testers

with open("api_response.json", "r", encoding="utf-8") as file:
    data = json.load(file)


result = get_active_testers(data)
print(result)

with open("report.json", "w", encoding="utf-8") as report_file:
    json.dump(result, report_file, ensure_ascii=False, indent=4)

