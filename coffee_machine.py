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
print(f"You selected {choice}. Price: {price}€")