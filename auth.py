users = {
    "admin": {"password": "admin123", "role": "admin"},
    "bob": {"password": "bob123", "role": "user"}
}

def login(username, password):
    user = users.get(username)
    if user and user["password"] == password:
        return user["role"]
    else:
        return None
