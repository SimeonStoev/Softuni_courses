input_string = input()
products_count = 0
products_quantity = 0
products_dict = {}

while input_string != "statistics":
    dict_pair = input_string.split(": ")
    if dict_pair[0] in products_dict.keys():
        products_dict[dict_pair[0]] += int(dict_pair[1])
    else:
        products_dict[dict_pair[0]] = int(dict_pair[1])
    input_string = input()

products_count = len(products_dict.keys())
products_quantity = sum(products_dict.values())

print(f"Products in stock:")
for key, value in products_dict.items():
    print(f"- {key}: {value}")
print(f"Total Products: {products_count}")
print(f"Total Quantity: {products_quantity}")