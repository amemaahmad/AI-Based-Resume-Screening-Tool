# utils/auth.py

def login_user(username, password):
    # You can connect to a DB later. This is just mock logic.
    valid_users = {
        "amema": "1234",
        "tayyaba": "4321"
    }
    return valid_users.get(username) == password
