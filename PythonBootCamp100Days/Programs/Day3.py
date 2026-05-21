#Treasure Game

print('''*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."` . "-._ /_______________|_______
|                   | |o;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/[Owais]
*******************************************************************************''')
direction = input("You are at cross road where you want to go 'Left' or 'Right' : ")
if direction == 'right':
    print("GAME OVER !!!")
else:
    swimWait = input("Swim or wait for boat if you want to wait type wait else type swim : ")
    if swimWait == 'swim':
        print("GAME OVER !!!")
    else:
        door = input("Choose any one door 'red', 'blue', 'yellow' : ")
        if door == 'yellow':
            print("Congrats You WON the Game :)")
        else:
            print("GAME OVER !!!")





#Love calculator
name1 = input("Enter Your Name")
name2 = input("Enter his/her Name")
together = name1.lower() + name2.lower()
print(together)
t = together.count("t")
r = together.count("r")
u = together.count("u")
e = together.count("e")

l = together.count("l")
o = together.count("o")
v = together.count("v")
e = together.count("e")

firstDigit = t + r + u + e
secondDigit = l + o + v + e
total = str(firstDigit) + str(secondDigit)
total =int(total)
if (total < 10) or (total > 90):
    print(f"You go together like coke and mentos your score is {total}")
elif (total >= 40) and (total <= 50):
    print(f"You go together like coke and mentos your score is {total}")
else:
    print(f"Your score is {total}")

#Pizza Delivery
print("Welcome to Pizza Delivery")
size = input("What size Pizza you want S,M,L ? ")
nonVeg = input("For Non Veg please type Y or N for Veg ")
extraCheese = input("For Extra Cheese please type Y else N ")
bill = 0
if size == 'S':
    bill = 15
elif size == 'M':
    bill = 20
elif size == 'L':
    bill = 25
if nonVeg == 'Y':
    if size == 'S':
        bill += 2
    else:
        bill +=3
if extraCheese == 'Y':
    bill = bill + 1
print(f"Fina Bill is {bill}")

#Leap year Program
year = int(input("Enter the year"))
if year % 4 == 0:
    if year % 100 == 0:
        if year % 400 == 0:
            print(f"{year} is a leap year")
        else:
            print(f"{year} not a leap year")
    else:
        print(f"{year} is a leap year")
else:
    print(f"{year} not a leap year")

# BMI Program
weight = int(input("Enter the weight in KG "))
height = float(input("Enter the Height in Meter "))
BMI = int(weight / (height * height))
if BMI <= 18:
    print(f"You are Underweight {BMI}")
elif BMI <= 25:
    print(f"You are Normal {BMI}")
elif BMI <= 30:
    print(f"You are slightly Overweight {BMI}")
elif BMI <= 35:
    print(f"You are Obese {BMI}")
else:
    print(f"You are clinically Overweight {BMI}")

number = int(input(f"Enter the number to find Odd Even {BMI}"))
if number % 2 == 0:
    print("Number is Even")
else:
    print("Number is Odd")
