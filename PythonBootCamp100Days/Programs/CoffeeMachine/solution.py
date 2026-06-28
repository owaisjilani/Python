from main import MENU, resources

machineStatus = True

def insert_coins():
    print("Please insert coins.")
    quarters= int(input("How many quarters?: "))
    dimes = int(input("How many dimes?: "))
    nickels = int(input("How many nickels?: "))
    pennies = int(input("How many pennies?: "))
    total = quarters * 0.25 + dimes * 0.10 + nickels * 0.05 + pennies * 0.01
    return round(total, 2)


def resource_check(choice):
    # Safely extract ingredients using 0 as a default if they don't exist
    ingredients = MENU[choice]["ingredients"]
    req_water = ingredients.get("water", 0)
    req_coffee = ingredients.get("coffee", 0)
    req_milk = ingredients.get("milk", 0)

    # 1. Check ingredients
    if req_water > resources["water"]:
        print("Sorry there is not enough water.")
        return False
    elif req_coffee > resources["coffee"]:
        print("Sorry there is not enough coffee.")
        return False
    elif req_milk > resources["milk"]:
        print("Sorry there is not enough milk.")
        return False
    return True


def verify_drinks(choice, total):
    if total >= MENU[choice]["cost"]:
        change = round(total - MENU[choice]["cost"], 2)
        print(f"Here is ${change} in change.")
        print(f"Here is your {choice} coffee. Enjoy!")
        resources["Money"] += MENU[choice]["cost"]
        # Deduct the ingredients safely now that payment is confirmed
        ingredients = MENU[choice]["ingredients"]
        resources["water"] -= ingredients.get("water", 0)
        resources["coffee"] -= ingredients.get("coffee", 0)
        resources["milk"] -= ingredients.get("milk", 0)
    else:
        print("Sorry that's not enough money. Money refunded.")
    pass


def order_coffee(choice):
    status= resource_check(choice)
    if status:
        total= insert_coins()
        print(f"You have inserted ${total}.")
        verify_drinks(choice, total)


while machineStatus:
    print("Welcome to the Coffee Machine!")
    order = input("What would you like? (espresso/latte/cappuccino): ")

    match order:
        case "report":
            print(f"Water: {resources['water']}ml")
            print(f"Milk: {resources['milk']}ml")
            print(f"Coffee: {resources['coffee']}g")
            print(f"Money: ${resources.get('Money', 0)}")

        case "espresso" | "latte" | "cappuccino":
            print(f"Processing a {order}.")
            order_coffee(order)

        case "off":
            print("Turning off the coffee machine. Goodbye!")
            machineStatus = False

        case _:
            print("Invalid order. Please try again.")

