def main():
    x = int(input("Number to Square: "))
    print(square(x))

def square(value):
    value = value ** 2
    if value > 30:
        print("very big numbah")
    elif value > 10:
        print("big numbah")
    else: 
        print("smol numbah")
    return value

main()