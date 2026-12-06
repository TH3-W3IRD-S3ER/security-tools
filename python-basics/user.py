users = [
    {"name": "ade", "role": "admin"},
    {"name": "bola", "role": "user"},
    {"name": "chika", "role": "admin"},
    {"name": "dayo", "role": "user"},
]

count = 0
 
for user in users :
           print(f"User {user ['name']} is  the {user ['role']}")

           if user ["role"] == "admin" :
                count = count + 1
           if user["name"] == "chika":
                              print(f"Warning: admin account {user['name']}")

print(f"Admins : {count}")
