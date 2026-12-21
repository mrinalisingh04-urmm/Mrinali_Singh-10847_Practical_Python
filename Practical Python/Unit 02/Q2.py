
# Q2.2 FUNCTIONAL DATA PIPELINE & RECURSIVE TOOLKIT

# Global variable
total_operations = 0


# Function to count operations
def count_operation():
    global total_operations
    total_operations += 1


# 1. RECURSIVE FIBONACCI FUNCTION

def fibonacci(n):

    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


def display_fibonacci(n):

    print("Fibonacci Sequence:")

    for i in range(n):
        print(fibonacci(i), end=" ")

    print()
    count_operation()


# 2. RECURSIVE FACTORIAL FUNCTION

def factorial(n):

    if n < 0:
        return "Factorial is not defined for negative numbers."

    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


# 3. RECURSIVE LIST SUM

def recursive_sum(numbers):

    if len(numbers) == 0:
        return 0

    return numbers[0] + recursive_sum(numbers[1:])


# 4. RECURSIVE BINARY SEARCH

def binary_search(arr, key, low, high):

    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == key:
        return mid

    elif key < arr[mid]:
        return binary_search(arr, key, low, mid - 1)

    else:
        return binary_search(arr, key, mid + 1, high)


# 5. DEFAULT ARGUMENT FUNCTION

def greet(name="User"):

    print("Welcome,", name)


# 6. KEYWORD ARGUMENT FUNCTION

def student_details(name, course, semester):

    print("Student Name:", name)
    print("Course:", course)
    print("Semester:", semester)


# 7. LOCAL AND GLOBAL SCOPE

def scope_demo():

    local_variable = 100

    print("Local Variable:", local_variable)
    print("Global Operations:", total_operations)


# 8. DATA TRANSFORMATION PIPELINE

def data_pipeline():

    numbers = input("Enter numbers separated by spaces: ")

    try:
        data = list(map(int, numbers.split()))

    except ValueError:
        print("Invalid input! Enter integers only.")
        return

    # Remove negative numbers using filter()
    positive = list(filter(lambda x: x >= 0, data))

    # Extract even numbers using filter()
    even = list(filter(lambda x: x % 2 == 0, positive))

    # Calculate discounted values (10% discount)
    discounted = list(map(lambda x: x * 0.90, even))

    # Calculate squares using map()
    squared = list(map(lambda x: x ** 2, even))

    print("Original List:", data)
    print("Non-negative Numbers:", positive)
    print("Even Numbers:", even)
    print("10% Discounted Values:", discounted)
    print("Squared Values:", squared)

    count_operation()


# MAIN MENU

while True:

    print("\n===== FUNCTIONAL TOOLKIT =====")
    print("1. Fibonacci Sequence")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Recursive Binary Search")
    print("5. Default Arguments")
    print("6. Keyword Arguments")
    print("7. Local and Global Scope")
    print("8. Data Transformation Pipeline")
    print("9. Total Operations Executed")
    print("10. Exit")

    choice = input("Enter your choice: ")

    if not choice.isdigit():
        print("Invalid input! Enter a number.")
        continue

    choice = int(choice)

    # OPTION 1: FIBONACCI

    if choice == 1:

        try:
            n = int(input("Enter number of terms: "))

            if n < 0:
                print("Enter a non-negative number.")
                continue

            display_fibonacci(n)

        except ValueError:
            print("Please enter a valid integer.")


    # OPTION 2: FACTORIAL

    elif choice == 2:

        try:
            n = int(input("Enter a number: "))

            if n < 0:
                print("Negative numbers are not allowed.")
                continue

            print("Factorial:", factorial(n))
            count_operation()

        except ValueError:
            print("Please enter a valid integer.")


    # OPTION 3: RECURSIVE LIST SUM

    elif choice == 3:

        try:
            numbers = list(
                map(int, input("Enter numbers separated by spaces: ").split())
            )

            print("List Sum:", recursive_sum(numbers))
            count_operation()

        except ValueError:
            print("Invalid input! Enter integers only.")


    # OPTION 4: RECURSIVE BINARY SEARCH

    elif choice == 4:

        try:
            arr = list(
                map(int, input("Enter sorted numbers: ").split())
            )

            arr.sort()

            key = int(input("Enter number to search: "))

            result = binary_search(arr, key, 0, len(arr) - 1)

            if result != -1:
                print("Element found at index:", result)
            else:
                print("Element not found.")

            count_operation()

        except ValueError:
            print("Invalid input!")


    # OPTION 5: DEFAULT ARGUMENTS

    elif choice == 5:

        name = input("Enter your name (press Enter for default): ")

        if name == "":
            greet()
        else:
            greet(name)

        count_operation()


    # OPTION 6: KEYWORD ARGUMENTS

    elif choice == 6:

        student_details(
            semester=3,
            course="AI & ML",
            name="Student"
        )

        count_operation()


    # OPTION 7: LOCAL AND GLOBAL SCOPE

    elif choice == 7:

        scope_demo()
        count_operation()


    # OPTION 8: DATA TRANSFORMATION PIPELINE

    elif choice == 8:

        data_pipeline()


    # OPTION 9: TOTAL OPERATIONS

    elif choice == 9:

        print("Total Operations Executed:", total_operations)


    # OPTION 10: EXIT

    elif choice == 10:

        print("Program terminated successfully.")
        break


    else:

        print("Invalid choice! Select between 1 and 10.")
        continue
