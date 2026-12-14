allowed_users = ["admin", "olga", "ivan"]
username = input()

if username not in allowed_users:
    print("Доступ закрыт")
else:
    print("Добро пожаловать")
