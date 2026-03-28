def letter(a,b):
    """this fuction can do printing the vaue of a and b bu using title keyword"""#<---docTypeString = Documentaion String
    Letter_a = a.title()
    Letter_b = b.title()
    return f"{Letter_a},{Letter_b}"

asd = letter("hallo","BUSY" )
print(asd)