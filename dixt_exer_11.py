def is_force_user_exists(force_user, dictionary):
    for key, value in dictionary.items():
        if force_user in value:
            return True
    return False


def del_force_user(force_user, dictionary):
    for key, value in dictionary.items():
        if force_user in value:
            value.remove(force_user)
            break


dict = {}
command = input()

while command != 'Lumpawaroo':
    if " | " in command:
        command = command.split(" | ")
        if not is_force_user_exists(command[1], dict):
            if command[0] in dict:
                dict[command[0]].append(command[1])
            else:
                dict[command[0]] = [command[1]]
    elif " -> " in command:
        command = command.split(" -> ")
        if is_force_user_exists(command[0], dict):
            del_force_user(command[0], dict)
            if command[1] in dict:
                dict[command[1]].append(command[0])
            else:
                dict[command[1]] = [command[0]]
        else:
            if command[1] in dict:
                dict[command[1]].append(command[0])
            else:
                dict[command[1]] = [command[0]]

        print(f"{command[0]} joins the {command[1]} side!")

    command = input()

for key, value in dict.items():
    if len(value) > 0:
        print(f"Side: {key}, Members: {len(value)}")
        for member in value:
            print(f"! {member}")
