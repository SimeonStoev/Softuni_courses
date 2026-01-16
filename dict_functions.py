def get_dict_from_string(input_list):
    bakery_dict = {}

    for index in range(0, len(input_list), 2):
        bakery_dict[input_list[index]] = int(input_list[index + 1])

    return bakery_dict