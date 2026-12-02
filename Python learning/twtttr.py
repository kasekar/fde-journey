def main():
    input_val = input("Input: ")
    output_val = ""
    for char in input_val:
        if char.lower() not in ['a', 'e', 'i', 'o', 'u']:
            output_val += char
    print("Output: " + output_val)

main()