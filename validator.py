
def get_active_testers(data: dict) -> list:
     active_testers = []
     for user in data.get('users', []):
         if user.get("role") == "tester" and user.get("is_active") == True:
              active_testers.append(user.get('name'))
     return active_testers



