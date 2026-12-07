
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Cannot divide by zero!"
    return a / b


def km_to_miles(km):
    return km * 0.621371


def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


def read_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Please enter a valid number!")


def main():
    while True:
        print("\n===== INTERACTIVE CALCULATOR =====")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Kilometres to Miles")
        print("6. Celsius to Fahrenheit")
        print("7. Quit")
        choice = input("Enter your choice (1-7): ")

        if choice in ["1", "2", "3", "4"]:
            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")

            if choice == "1":
                result = add(a, b)
            elif choice == "2":
                result = subtract(a, b)
            elif choice == "3":
                result = multiply(a, b)
            else:
                result = divide(a, b)

            print("Result:", result)

        elif choice == "5":
            km = read_number("Enter kilometres: ")
            print("Miles:", km_to_miles(km))

        elif choice == "6":
            celsius = read_number("Enter Celsius: ")
            print("Fahrenheit:", celsius_to_fahrenheit(celsius))

        elif choice == "7":
            print("Thank you for using the calculator!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
