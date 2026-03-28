def add(a ,b):
    return a + b

def subtracte(a,b):
    return a - b

def multiply(a , b):
    return a * b

def divide(a ,b):
    return a / b

oprators = {
    "+" : add,
    "-" : subtracte,
    "*" : multiply,
    "/" : divide
}

def calculator():
    num1 = float(input("enter the number one: "))
    for symbol in oprators:
        print(symbol)
    countinue = True
    while countinue:
        oprator_symbol = input("pick up one Oprator from these : ")
        num2 = float(input("enter the next number : "))
        cal_function = oprators[oprator_symbol]
        awnser = cal_function(num1,num2)
        print(f"{num1} {oprator_symbol} {num2} = {awnser}")

        if input("press y to countinnue the calculations with {awnser} and for stoping the function press n: ") == "y":
            num1 = awnser
        else:
            countinue = False
        

calculator()



