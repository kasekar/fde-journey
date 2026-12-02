def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    valid = True
    #min 2, max 6
    if 2 <= s <= 6:
        for index, char in enumerate(str(s)):
            #start with 2 letters
            if index < 2 and char.isalpha() == False:
                valid = False
            #no numbers in the middle, cannot start with 0
            elif char.isdigit() and s[index]
            
            #no periods, spaces or punctuation marks 
    return valid

main()