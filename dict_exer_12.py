users = {}
languages = {}
string = input()

while string != "exam finished":
    user_data = string.split("-")
    if user_data[1] == "banned":
        if user_data[0] in users:
            users.pop(user_data[0])
    else:
        if user_data[0] not in users:
            users[user_data[0]] = int(user_data[2])
        else:
            if int(user_data[2]) > users[user_data[0]]:
                users[user_data[0]] = int(user_data[2])

        if user_data[1] not in languages:
            languages[user_data[1]] = 0
        languages[user_data[1]] = languages[user_data[1]] + 1

    string = input()

print("Results:")
for key, value in users.items():
    print(f"{key} | {value}")
print("Submissions:")
for key, value in languages.items():
    print(f"{key} - {value}")
