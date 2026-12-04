
"""
Interactive Calculator & Unit Converter
Intern Circle - Project 01
"""

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a number.")


def calculator():
    while True:
        print("\n--- BASIC CALCULATOR ---")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Back to Main Menu")

        choice = input("Choose an option: ")

        if choice == "5":
            break

        if choice not in ["1", "2", "3", "4"]:
            print("Invalid choice!")
            continue

        a = get_number("Enter first number: ")
        b = get_number("Enter second number: ")

        if choice == "1":
            print("Result:", a + b)
        elif choice == "2":
            print("Result:", a - b)
        elif choice == "3":
            print("Result:", a * b)
        elif choice == "4":
            if b == 0:
                print("Error! Cannot divide by zero.")
            else:
                print("Result:", a / b)


def currency_converter():
    while True:
        print("\n--- CURRENCY CONVERTER ---")
        print("1. INR to USD")
        print("2. USD to INR")
        print("3. Back to Main Menu")

        choice = input("Choose an option: ")

        if choice == "3":
            break

        if choice not in ["1", "2"]:
            print("Invalid choice!")
            continue

        rate = get_number("Enter INR value of 1 USD: ")

        if rate <= 0:
            print("Exchange rate must be positive!")
            continue

        amount = get_number("Enter amount: ")

        if amount < 0:
            print("Amount cannot be negative!")
            continue

        if choice == "1":
            print("USD:", round(amount / rate, 2))
        else:
            print("INR:", round(amount * rate, 2))

        print("Note: Exchange rate is entered manually.")


def distance_converter():
    while True:
        print("\n--- DISTANCE CONVERTER ---")
        print("1. KM to Miles")
        print("2. Miles to KM")
        print("3. Back to Main Menu")

        choice = input("Choose an option: ")

        if choice == "3":
            break

        if choice not in ["1", "2"]:
            print("Invalid choice!")
            continue

        distance = get_number("Enter distance: ")

        if distance < 0:
            print("Distance cannot be negative!")
            continue

        if choice == "1":
            print("Miles:", round(distance * 0.621371, 3))
        else:
            print("Kilometers:", round(distance / 0.621371, 3))


def temperature_converter():
    while True:
        print("\n--- TEMPERATURE CONVERTER ---")
        print("1. Celsius to Fahrenheit")
        print("2. Fahrenheit to Celsius")
        print("3. Back to Main Menu")

        choice = input("Choose an option: ")

        if choice == "3":
            break

        if choice not in ["1", "2"]:
            print("Invalid choice!")
            continue

        temp = get_number("Enter temperature: ")

        if choice == "1":
            result = (temp * 9/5) + 32
            print("Fahrenheit:", round(result, 2))
        else:
            result = (temp - 32) * 5/9
            print("Celsius:", round(result, 2))


def main():
    while True:
        print("\n================================")
        print(" INTERACTIVE CALCULATOR")
        print("================================")
        print("1. Basic Calculator")
        print("2. Currency Converter")
        print("3. Distance Converter")
        print("4. Temperature Converter")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            calculator()
        elif choice == "2":
            currency_converter()
        elif choice == "3":
            distance_converter()
        elif choice == "4":
            temperature_converter()
        elif choice == "5":
            print("Thank you! Goodbye!")
            break
        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
