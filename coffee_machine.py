# variables
preis = 0

# dictionary for coffe types
coffee_dict = {
    "Latte": 5,
    "Espresso": 3,
    "Cappuccino": 4.5
}

# currency --> euro €
currency = "€"



def main():
    print_menu(coffee_dict, currency)
    choice = get_user_choice()
    price = process_choice(choice, coffee_dict, currency)

    if price is not None:
        payment_function(price, currency)



def payment_function(preis, currency):
    print("Your total is " + preis + currency + ".")
    print("Payment is possible with following coins:")
    print("0.10, 0.20, 0.50, 1.0, 2.0")

def print_menu(coffee_dict, currency):
    print("Coffee Machine")
    print("Select one of the following Options:")
    for key, value in coffee_dict.items():
        print(f"{key}: {value} {currency}")


def get_user_choice():
    return input("What would you like to order? ")


def process_choice(choice, coffee_dict, currency):
    if choice in coffee_dict:
        price = coffee_dict[choice]
        print(f"You selected {choice}. Price: {price}{currency}")
        print(f"Here is your {choice}")
        return price
    else:
        print("Invalid choice. Please select a valid product.")
        return None
payment_function(price, currency)
