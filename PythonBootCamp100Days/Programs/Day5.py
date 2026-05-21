import random
#random Password Generator
letter = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'M', 'Z']
number = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbol = [',', '%', '&', '$', '#', '@', '!', '*', '(', ')']
print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input("How many symbol you want ?\n"))
nr_numbers = int(input("How many numbers would you like?\n"))
#Easy Level
password = ""
for char in range(1, nr_letters+1):
    password += random.choice(letter)
for char in range(1, nr_symbols+1):
    password += random.choice(symbol)
for char in range(1, nr_numbers+1):
    password += random.choice(number)
print(f"Your password is {password}")

#Hard Level
password_list = []
for char in range(1, nr_letters+1):
    password_list.append(random.choice(letter))
for char in range(1, nr_symbols+1):
    password_list += random.choice(symbol)
for char in range(1, nr_numbers+1):
    password_list += random.choice(number)
print(password_list)
random.shuffle(password_list)
print(password_list)
password = ""
for char in password_list:
    password += char
print(f"Your password is {password}")

#Loops Concept
fruits = ['Apple', 'Peach', 'Pear']
for fruit in fruits:
    print(fruit)

#FizzBuzz Interview Program
for number in range(1,10):
    if number % 3 == 0 and number % 5 == 0:
        print("FizzBuzz")
    elif number % 3 == 0:
        print("Fizz")
    elif number % 5 == 0:
        print("Buzz")
    else:
        print(number)

#Adding Even Numbers
even_sum =0
target = int(input())
for even in range(2,target+1):
    if int(even) % 2 == 0:
        print(even)
        even_sum += even
print(f"Even sum is {even_sum}")

#Student_heights = [180 124 165 173 189 169 146]
student_heights = input().split()
for n in range(0, len(student_heights)):
    student_heights[n] = int(student_heights[n])

print(student_heights)
print(len(student_heights))

#Highest Num in list

highest =0
for high in student_heights:
    if high>highest:
        highest = high
print(f"The highest number is {highest}")

#Sum of 100 numbers
total = 0
for snum in range(0,101):
    total += snum
print(f"Total Range Sum is {total}")

#Average Height Code
total_sum = 0
count = 0
for sum in student_heights:
    total_sum += sum
    count=count+1
print(f" : Total Sum:{total_sum} and Total Student is: {count}")
average = round(total_sum / count)
print(f"Average is {average}")

