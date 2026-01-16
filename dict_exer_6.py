command = input()
products = {}

while command != "buy":
    product = command.split(" ")
    if product[0] not in products:
        products[product[0]] = {"price": 0, "quantity": 0}
    if products[product[0]]["price"] != float(product[1]):
        products[product[0]]["price"] = float(product[1])
    products[product[0]]["quantity"] += int(product[2])

    command = input()

for key in products:
    print(f"{key} -> {products[key]['price'] * products[key]['quantity']:.2f}")
