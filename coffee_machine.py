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

# Funtion for payment
def payment_function(preis, currency):
    print("Your total is " + preis + currency + ".")
    print("Payment is possible with following coins:")
    print("0.10, 0.20, 0.50, 1.0, 2.0")

# dictionary for coffe types
coffee_dict = {
    "Latte": 5,
    "Espresso": 3,
    "Cappuccino": 4.5
}

# currency --> euro €

print("Coffee Machine")
print("Select one of the following Options:")
for key, value in coffee_dict.items():
    print(f"{key}: {value} {currency}")

choice = input("What would you like to order? ")

price = coffee_dict[choice]
if choice in coffee_dict:
    price = coffee_dict[choice]
    print(f"You selected {choice}. Price: {price}€")
else:
    print("Invalid choice. Please select a valid product.")

print(f"Here is your {choice}")
payment_function(price, currency)