def get_dict_from_string(input_list):
    bakery_dict = {}

    for index in range(0, len(input_list), 2):
        bakery_dict[input_list[index]] = int(input_list[index + 1])

    return bakery_dict

bakery_input = input().split(" ")
bakery_dict = get_dict_from_string(bakery_input)
products = input().split(" ")

for product in products:
    if product in bakery_dict:
        print(f"We have {bakery_dict[product]} of {product} left")
    else:
        print(f"Sorry, we don't have {product}")