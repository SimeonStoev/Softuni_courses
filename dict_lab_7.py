n = int(input())
dictionary = {}

for i in range(1, n+1):
    key = input()
    value = input()
    if key not in dictionary:
        dictionary[key] = []
    dictionary[key].append(value)

for key in dictionary:
    result = key + " - " + ", ".join(dictionary[key])
    print(result)