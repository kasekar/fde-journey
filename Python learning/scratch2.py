def main():
    number_list = [10, 21, 23, 24, 64]
    name_to_age = {
        "Karthik": 28,
        "Crystal": 29,
        "John": 24 
    }

    for number in number_list:
        if number % 2 == 0: print(number) 

    for name, age in name_to_age.items():
        if age > 20:
            print("Can Drink")
        else:
            print("Cannot Drink")

main()