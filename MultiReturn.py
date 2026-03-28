def letter(a,b):
    if a == "" and b == "":
        return "enter the words in a and b"
    Letter_a = a.title()
    Letter_b = b.title()
    return f"{Letter_a},{Letter_b}"

print(letter(input("enter the sting for a: "),input("enter the sting for b: ")))