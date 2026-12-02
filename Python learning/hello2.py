def main():
    hello()
    name = input("What is your name? ").strip().title() #remove white spaces and title case the first letter woah
    hello(name)

def hello(name="world world"):
   
    #split name
    first, last = name.split(" ")
    print(f"Hello {first}")

main()