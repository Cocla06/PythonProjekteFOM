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
def payment_function():
    print("Your total is " + preis + ".")
    print("Payment is possible with following coins:")
    print("0.10, 0.20, 0.50, 1.0, 2.0")