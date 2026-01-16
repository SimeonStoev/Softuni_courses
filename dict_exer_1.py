string = input().replace(" ", "")
char_dict = {}

for char in string:
    if char not in char_dict:
        char_dict[char] = 0
    char_dict[char] += 1

for key in char_dict:
    print(f"{key} -> {char_dict[key]}")