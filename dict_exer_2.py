resource = input()
dict = {}

while resource != "stop":
    resource_count = int(input())
    if resource not in dict:
        dict[resource] = 0
    dict[resource] += resource_count
    resource = input()

for key, value in dict.items():
    print(f"{key} -> {value}")
