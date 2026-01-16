bakery_input = input().split(" ")
bakery_dict = {}

for index in range(0, len(bakery_input), 2):
    bakery_dict[bakery_input[index]] = int(bakery_input[index + 1])

print(bakery_dict)