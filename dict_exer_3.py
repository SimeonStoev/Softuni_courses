countries = input().split(", ")
capitals = input().split(", ")
capitals_dict = {country: capital for country, capital in zip(countries, capitals)}
for key, value in capitals_dict.items():
    print(f"{key} -> {value}")