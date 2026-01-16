string_input = ""

while True:
    try:
        line = input().lower()
        if line == "":
            break
        string_input += line + " "
    except EOFError:
        break

string_input = string_input.strip().split(" ")

materials = {}
legendary_item = ""
legendary_items = {"shards": "Shadowmourne", "fragments": "Valanyr", "motes": "Dragonwrath"}

for index in range(0, len(string_input), 2):
    if string_input[index + 1] not in materials:
        materials[string_input[index + 1]] = 0
    materials[string_input[index + 1]] += int(string_input[index])

    if string_input[index + 1] in ("shards", "fragments", "motes") and materials[string_input[index + 1]] >= 250:
        legendary_item = legendary_items[string_input[index + 1]]
        materials[string_input[index + 1]] -= 250
        break

if legendary_item != "":
    print(f"{legendary_item} obtained!")

if "shards" in materials:
    print(f"shards: {materials['shards']}")
    materials.pop("shards")
else:
    print(f"shards: 0")

if "fragments" in materials:
    print(f"fragments: {materials['fragments']}")
    materials.pop("fragments")
else:
    print(f"fragments: 0")

if "motes" in materials:
    print(f"motes: {materials['motes']}")
    materials.pop("motes")
else:
    print(f"motes: 0")

for key, value in materials.items():
    print(f"{key}: {value}")
