users = {"alice": "1234", "bob": "password"}

username = input("Enter username: ")
password = input("Enter password: ")

def accept_login(users, username, password):
    if username not in users:
        return "Username not found"
    if users[username] != password:
        return "Wrong password"
    return "Login successful"

print(accept_login(users, username, password))



