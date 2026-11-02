# Variables & Constants
currency = "€"

# Ressourcen-Bestand (2 Liter Wasser = 2000 ml, 1 kg Kaffee = 1000 g)
water_tank = 2000
coffee_container = 1000

# Erlaubte Münzen
valid_coins = [0.10, 0.20, 0.50, 1.0, 2.0]

# Dictionary mit Preisen und Rezepten
coffee_dict = {
    "Latte": {
        "price": 5.0,
        "water": 150,
        "coffee": 15
    },
    "Espresso": {
        "price": 3.0,
        "water": 30,
        "coffee": 10
    },
    "Cappuccino": {
        "price": 4.5,
        "water": 50,
        "coffee": 20
    }
}


# Funktion für die Bezahlung
def payment_function(price, currency):
    inserted_money = 0.0
    print(f"\nYour total is {price}{currency}.")
    print("Accepted coins: 0.10, 0.20, 0.50, 1.0, 2.0")

    # Schleife läuft, solange noch nicht genug Geld eingeworfen wurde
    while inserted_money < price:
        remaining = price - inserted_money
        print(f"Still to pay: {remaining:.2f}{currency}")

        try:
            coin = float(input("Insert coin: "))
            if coin in valid_coins:
                inserted_money += coin
            else:
                print("Invalid coin! Please use: 0.10, 0.20, 0.50, 1.0, 2.0")
        except ValueError:
            print("Please enter a valid number for the coin.")

    # Wechselgeld berechnen (falls zu viel eingeworfen wurde)
    change = inserted_money - price
    if change > 0:
        print(f"Payment successful! Your change is {change:.2f}{currency}.")
    else:
        print("Payment successful! Exact amount received.")

    return True


# Main Program
print("Coffee Machine")
print(f"[Status] Wassertank: {water_tank} ml | Kaffeebehälter: {coffee_container} g")
print("Select one of the following Options:")

for key, data in coffee_dict.items():
    print(f"- {key}: {data['price']} {currency} ({data['water']}ml Wasser, {data['coffee']}g Kaffee)")

choice = input("\nWhat would you like to order? ").strip().title()

if choice in coffee_dict:
    product = coffee_dict[choice]
    price = product["price"]
    needed_water = product["water"]
    needed_coffee = product["coffee"]

    # 1. Ressourcen prüfen
    if water_tank >= needed_water and coffee_container >= needed_coffee:

        # 2. Bezahlfunktion aufrufen (wartet, bis genug Geld da ist)
        if payment_function(price, currency):
            # Ressourcen abziehen
            water_tank -= needed_water
            coffee_container -= needed_coffee

            print(f"\nZubereitung... ({needed_water} ml Wasser & {needed_coffee}g Kaffee verwendet)")
            print(f"☕ Here is your {choice}! Enjoy!")

            # Aktuellen Stand anzeigen
            print(f"\n[Status] Restbestand: {water_tank} ml Wasser | {coffee_container} g Kaffee")
    else:
        print("\nNot enough resources! Please refill water or coffee.")
else:
    print("\nInvalid choice. Please select a valid product.")