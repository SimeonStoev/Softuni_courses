command = input()
dict = {}

while not command.isdigit():
    command = command.split("-")
    dict[command[0]] = command[1]
    command = input()

for index in range(int(command)):
    name = input()
    if name in dict:
        print(f"{name} -> {dict[name]}")
    else:
        print(f"Contact {name} does not exist.")