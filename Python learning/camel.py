def main():
    camel_case = input("camelCase: ")
    snake_case = camel_case
    for char in camel_case:
        if char.isupper():
            snake_case = snake_case.replace(char, '_' + char.lower())
    print("snake_case: " + snake_case)


main()