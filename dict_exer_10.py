string = input()
companies = {}

while string != "End":
    company_list = string.split(" -> ")
    if company_list[0] not in companies:
        companies[company_list[0]] = []
    if company_list[1] not in companies[company_list[0]]:
        companies[company_list[0]].append(company_list[1])
    string = input()

for key, value in companies.items():
    print(f"{key}")
    for item in value:
        print(f"-- {item}")
