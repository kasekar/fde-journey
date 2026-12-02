#Input Asking the question
answer = input("What is the Answer to the Great Question of Life, the Universe, and Everything Else?")
#if response is 42 or forty-two or forty two then print yes
match answer.strip().title():
    case "42" | "Forty-Two" | "Forty Two":
        print("Yes")
    case _:
        print("No")