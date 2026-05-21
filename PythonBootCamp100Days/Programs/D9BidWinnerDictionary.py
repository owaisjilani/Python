def bid_winner(dict):
    highest = 0
    for key in dict:
        if int(dict[key]) > highest:
            highest = int(dict[key])
            winner = key
    print(f"The winner is {winner} with a bid of ${highest}")

bidding_finished = False
while not bidding_finished:
    name = input("What is your name? ")
    bid = input("What is your bid? ")
    dict = {}
    dict[name] = bid
    another = input("Are there any other bidders? Type 'yes' or 'no'. ")
    if another == "no":
        bidding_finished = True
        bid_winner(dict)



dict1 = {1: 67, 2: 89, 3: 90, 4: 78, 5: 90}
print(dict1[4])
dict2 = {1: "owais", 2: "ali", 3: "khan", 4: "ahmed", 5: "khan"}
print(dict2[4])
dict2[67] = "Zoraiz"
print(dict2)
dict1 = {}
print(dict1)
for key in dict2:
    print(key, dict2[key])

student_scores = {
    "Harry": 81,
    "Ron": 78,
    "Hermione": 99,
    "Draco": 74,
    "Neville": 62,
}
# 🚨 Don't change the code above 👆
# TODO-1: Create an empty dictionary called student_grades.
student_grades = {}

# TODO-2: Write your code below to add the grades to student_grades.👇

for key in student_scores:
    if int(student_scores[key]) >= 91:
        student_grades[key] = "Outstanding"
    elif int(student_scores[key]) >= 81:
        student_grades[key] = "Exceeds Expectations"
    elif int(student_scores[key]) >= 71:
        student_grades[key] = "Acceptable"
    else:
        student_grades[key] = "Fail"

# 🚨 Don't change the code below 👇
print(student_grades)

country = input()  # Add country name
visits = int(input())  # Number of visits
list_of_cities = eval(input())  # create list from formatted string

travel_log = [
    {
        "country": "France",
        "visits": 12,
        "cities": ["Paris", "Lille", "Dijon"]
    },
    {
        "country": "Germany",
        "visits": 5,
        "cities": ["Berlin", "Hamburg", "Stuttgart"]
    },
]


# Do NOT change the code above 👆

# TODO: Write the function that will allow new countries
# to be added to the travel_log.
def add_new_country(country, visits, list_of_cities):
    ncountry = {}
    ncountry["country"] = country
    ncountry["visits"] = visits
    ncountry["cities"] = list_of_cities
    travel_log.append(ncountry)


# Do not change the code below 👇
add_new_country(country, visits, list_of_cities)
print(f"I've been to {travel_log[2]['country']} {travel_log[2]['visits']} times.")
print(f"My favourite city was {travel_log[2]['cities'][0]}.")
