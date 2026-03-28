def Leap_Year(a):
    if a %4 == 0:
        if a % 100 == 0:
            if a % 400 == 0:
                print(f"{a} is a leap year")
            else:
                print(f"{a} not a leap year")
        else:
            print("leap Year")
    else:
        print("not leap year")   
        
        
def Leap_monthe(d , a):
    day = [31,28,31,30,31,30,31,30,31,30,31,30]
    if d == 2 and a:
        return 29
    else:
        return day[d-1]
        
    
                         

year = int(input("enter the year: "))
monthe = int(input("enter the monthe: "))
Leap_Year(year)
days = Leap_monthe(monthe , year)
print(days)
