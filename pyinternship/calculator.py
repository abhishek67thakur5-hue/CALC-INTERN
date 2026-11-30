"""Menu-driven calculator and unit converter (command line)."""

# Conversion factors live in one place so they are easy to change.
FACTORS = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462,
}


def read_number(prompt):
    """Keep asking until the user types a valid number."""
    while True:
        text = input(prompt).strip()
        try:
            return float(text)
        except ValueError:
            print("  That is not a number. Please try again (example: 12.5).")


def add(a, b):
    """Return a + b."""
    return a + b


def subtract(a, b):
    """Return a - b."""
    return a - b


def multiply(a, b):
    """Return a * b."""
    return a * b


def divide(a, b):
    """Return a / b, or a clear message if b is zero."""
    if b == 0:
        return "Error: cannot divide by zero."
    return a / b


def km_to_miles(km):
    """Convert kilometres to miles."""
    return km * FACTORS["km_to_miles"]


def celsius_to_fahrenheit(c):
    """Convert Celsius to Fahrenheit."""
    return c * 9 / 5 + 32


def kg_to_pounds(kg):
    """Convert kilograms to pounds."""
    return kg * FACTORS["kg_to_pounds"]


def show_menu():
    """Print the main menu."""
    print("\n===== CALCULATOR =====")
    print("1  Add")
    print("2  Subtract")
    print("3  Multiply")
    print("4  Divide")
    print("5  Convert units")
    print("6  Quit")


def show_convert_menu():
    """Print the conversion sub-menu."""
    print("\n--- Convert ---")
    print("a  Kilometres to miles")
    print("b  Celsius to Fahrenheit")
    print("c  Kilograms to pounds")


def do_arithmetic(choice):
    """Ask for two numbers and run the chosen operation."""
    operations = {"1": add, "2": subtract, "3": multiply, "4": divide}
    a = read_number("First number: ")
    b = read_number("Second number: ")
    print("Result:", operations[choice](a, b))


def do_conversion():
    """Ask which conversion to run, then run it."""
    show_convert_menu()
    while True:
        pick = input("Choose a, b or c: ").strip().lower()
        if pick in ("a", "b", "c"):
            break
        print("  Please type a, b or c.")

    if pick == "a":
        print(f"Result: {km_to_miles(read_number('Kilometres: ')):.3f} miles")
    elif pick == "b":
        print(f"Result: {celsius_to_fahrenheit(read_number('Celsius: ')):.2f} F")
    else:
        print(f"Result: {kg_to_pounds(read_number('Kilograms: ')):.3f} pounds")


def main():
    """Run the menu until the user quits."""
    while True:
        show_menu()
        choice = input("Choose 1-6: ").strip()
        if choice in ("1", "2", "3", "4"):
            do_arithmetic(choice)
        elif choice == "5":
            do_conversion()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("  Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()