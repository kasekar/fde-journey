number_list = [45, 16, 23, 56, 75]

name_to_age = {
    "Jared":13,
    "Dylan": 25,
    "Lisa": 34
}

for num in number_list:
    print(num)

for name, age in name_to_age.items():
    if age >= 18:
        print(f"{name}: {age}")

for num in number_list:
    if num % 2 == 0:
        print(num)