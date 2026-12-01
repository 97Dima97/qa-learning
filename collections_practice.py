api_response = {
    "meta": {"total": 2, "page": 1},
    "users": [
        {
            "id": 101,
            "username": "qa_master",
            "profile": {
                "city": "Kurgan",
                "skills": ["Python", "Git", "SQL"]
            }
        },
        {
            "id": 102,
            "username": "new_tester",
            "profile": {
                "skills": ["Manual QA"]
            }
        }
    ]
}

user_skill_number_two = api_response["users"][0]["profile"]["skills"][1]
print(user_skill_number_two)

get_city = api_response["users"][1]["profile"].get("city", "Город не указан")
print(get_city)

set_skill = set(api_response["users"][0]["profile"]["skills"])
set_skill.add("Pytest")
print(set_skill)