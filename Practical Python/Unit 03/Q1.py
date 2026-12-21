
# Q3.1 FAULT-TOLERANT SCIENTIFIC CALCULATOR & LOGGER

import math
import datetime

# Global variables
total_operations = 0
history = []

# Custom Exception
class NegativeSqrtError(Exception):
    pass


# Lambda function
square = lambda x: x ** 2


# Function to save valid calculations
def save_history(operation, result):

    history.append({
        "operation": operation,
        "result": result,
        "time": datetime.datetime.now().strftime("%H:%M:%S")
    })


# Scientific Calculator
def calculator():

    global total_operations

    print("\n===== SCIENTIFIC CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Logarithm")
    print("8. Sine")
    print("9. Cosine")
    print("10. Tangent")
    print("11. Square")

    choice = input("Enter your choice: ")

    if not choice.isdigit():
        print("Invalid choice!")
        return

    choice = int(choice)

    try:

        if choice in [1, 2, 3, 4, 5]:

            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if choice == 1:
                result = a + b
                operation = "Addition"

            elif choice == 2:
                result = a - b
                operation = "Subtraction"

            elif choice == 3:
                result = a * b
                operation = "Multiplication"

            elif choice == 4:
                result = a / b
                operation = "Division"

            elif choice == 5:
                result = a ** b
                operation = "Power"

        elif choice in [6, 7, 8, 9, 10, 11]:

            a = float(input("Enter a number: "))

            if choice == 6:

                if a < 0:
                    raise NegativeSqrtError(
                        "Square root of negative number is not allowed."
                    )

                result = math.sqrt(a)
                operation = "Square Root"

            elif choice == 7:

                if a <= 0:
                    raise ValueError(
                        "Logarithm is defined only for positive numbers."
                    )

                result = math.log(a)
                operation = "Logarithm"

            elif choice == 8:
                result = math.sin(math.radians(a))
                operation = "Sine"

            elif choice == 9:
                result = math.cos(math.radians(a))
                operation = "Cosine"

            elif choice == 10:
                if a % 180 == 90:
                    raise ValueError("Tangent is undefined at this angle.")

                result = math.tan(math.radians(a))
                operation = "Tangent"

            elif choice == 11:
                result = square(a)
                operation = "Square"

        else:
            print("Invalid calculator option!")
            return

    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")

    except ValueError as e:
        print("Value Error:", e)

    except NegativeSqrtError as e:
        print("Custom Error:", e)

    except OverflowError:
        print("Error: Result is too large.")

    except Exception as e:
        print("Unexpected Error:", e)

    else:

        if not math.isfinite(result):
            print("Error: Result is not a finite number.")
            return

        print("Result:", result)

        total_operations += 1

        save_history(operation, result)

    finally:
        print("Calculator operation completed.")
        print("Audit Status: Checked")


# Display calculation history
def show_history():

    print("\n===== CALCULATION HISTORY =====")

    if not history:
        print("No valid calculations found.")

    else:
        for item in history:

            print("Operation:", item["operation"])
            print("Result:", item["result"])
            print("Time:", item["time"])
            print("------------------------")


# Main Menu
while True:

    print("\n===== MAIN MENU =====")
    print("1. Scientific Calculator")
    print("2. View Calculation History")
    print("3. Total Valid Operations")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if not choice.isdigit():
        print("Invalid input! Enter a number.")
        continue

    choice = int(choice)

    if choice == 1:
        calculator()

    elif choice == 2:
        show_history()

    elif choice == 3:
        print("Total Valid Operations:", total_operations)

    elif choice == 4:
        print("Thank you! Calculator closed.")
        break

    else:
        print("Invalid choice!")
