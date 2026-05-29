users = {}
history_db = {}

def register(user, pwd):
    if user in users:
        return False
    users[user] = pwd
    history_db[user] = []
    return True

def login(user, pwd):
    return users.get(user) == pwd

def add_history(user, value):
    if user in history_db:
        history_db[user].append(value)

def get_history(user):
    return history_db.get(user, [])