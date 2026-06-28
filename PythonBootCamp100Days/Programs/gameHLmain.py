import random
import game_data
import art

count = 0

def get_random_data():
    return random.choice(game_data.data)

def display_data(data):
    print(f"Compare A: {data['name']}, a {data['description']}, from {data['country']}")
    print(art.vs)

def display_data_b(data):
    print(f"Against B: {data['name']}, a {data['description']}, from {data['country']}")

while True:
    data_a= get_random_data()
    display_data(data_a)
    data_b = get_random_data()
    display_data_b(data_b)

    input_answer = input("Who has more followers? Type 'A' or 'B': ")

    match input_answer:
        case 'A':
            if data_a['follower'] > data_b['follower']:
                count += 1
                print("You're right!")
            else:
                print("You're wrong! Game Over!")
                print(f"Your Total Score is {count}")
                break

        case 'B':
            if data_b['follower'] > data_a['follower']:
                count += 1
                print("You're right!")
            else:
                print("You're wrong! Game Over!")
                print(f"Your Total Score is {count}")
                break
        case _:
            print("Invalid input! Game Over!")
            print(f"Your Total Score is {count}")
            break

