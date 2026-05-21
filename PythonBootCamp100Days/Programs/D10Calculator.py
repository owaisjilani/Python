def add(n1, n2):
    return n1 + n2


def subtract(n1, n2):
    return n1 - n2


def multiply(n1, n2):
    return n1 * n2


def divide(n1, n2):
    return n1 / n2


def calculation():
    continue_cal = True
    num1 = 0
    num1 = float(input("Enter the first number"))
    while continue_cal:
        operations = {"+": add, "*": multiply, "-": subtract, "/": divide}
        operation = input("Enter the operation")
        num2 = float(input("Enter the next number"))
        answer = operations[operation](num1, num2)
        inp = input("Do you want to continue? Press Enter to continue or type 'no' to exit")
        if inp == "y":
            num1 = answer
        else:
            continue_cal = False
            print(f"Your answer is {answer}")

calculation()
#Leap year Program
leap_year = False
year = int(input("Enter the year"))
if year % 4 == 0:
    if year % 100 == 0:
        if year % 400 == 0:
            print(f"{year} is a leap year")
            leap_year = True
        else:
            print(f"{year} not a leap year")
    else:
        print(f"{year} is a leap year")
        leap_year = True
else:
    print(f"{year} not a leap year")


def days_in_month(month, leap_year):
    month_days = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if leap_year:
        month_days[2] = 29
    return month_days[month]


month = int(input("Enter the month"))
days = days_in_month(month, leap_year)
print(f"{month} has {days} days")

a = ("this iS a ExAmple of title caPitAL")
print(a.title())
print(a.capitalize())
print(a.upper())
print(a.lower())
