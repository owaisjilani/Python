#Tip Calculator
billAmount = float(input("How much was the total Bill: "))
tipPercentage= int(input("How much Percent you want to give a tip : 10, 12 ,15 ?: "))
totalMember=int(input("Split among how many people: "))
tipAmt=round(tipPercentage/100*billAmount,2)
print (f"Tip Amount is {tipAmt}")
totalAmt=round(float(billAmount+tipAmt),2)
print (f"Total Amount is {totalAmt}")
splitAmt=round(totalAmt/totalMember,2)
splitA="{:.2f}".format(splitAmt)  # Formatting upto two decimal
print(totalAmt)
print(f"This much amount should be splitted among {totalMember} : {splitA}")

#Data Type
#String
print("Hello"[4])
print("123" + "345")  #Concatenation

#Integer
print(123 + 345)
print(123_345_678)

#Float
print(123_45.345)  # Output = 12345.345

#Boolean
print(True)
print(False)
#print(false) # Output= Error

print(len("123"))

#Type Casting Integer to String using function str() and int()
name = len(input("Enter your Name : "))
print("Your Name has " + str(name) + " Characters")

inputNumber = input("Enter Two Digit Number")
sumResult = int(inputNumber[0]) + int(inputNumber[1])
print(sumResult)
print("Sum of two digit number is " + str(sumResult))

#PEDMAS LR RULE
print(3*(3+3)/3-3)

# BMI Program
weight = int(input("Enter the weight in KG "))
height = float(input("Enter the Height in Meter "))
BMI = weight/(height*height)
print(int(BMI))

#Rounding the digit decimal places using round()
print(8/3)
print(8//3)
print(round(8/3,2))

#f- String
score = 56
height = 1.67
isWinner = True
print(f"Your Score is {score} and height is {height} and you are winning = {isWinner}")


#Program for How many week Left
ageUser= int(input("Enter your age"))
years = 90-ageUser
weeks = years * 52
print(f"You have left with {weeks} weeks")