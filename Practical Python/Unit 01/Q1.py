
# MENU-DRIVEN NUMBER THEORY & PATTERN SUITE

while True:

    print("\n===== NUMBER THEORY & PATTERN SUITE =====")
    print("1. Prime Factors and Prime Check")
    print("2. Armstrong and Palindrome Verification")
    print("3. GCD and LCM Calculation")
    print("4. Numeric Pyramid Pattern")
    print("5. Future Option")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    # Input validation
    if not choice.isdigit():
        print("Invalid input! Please enter a numeric choice.")
        continue

    choice = int(choice)

    # OPTION 1: PRIME FACTORS AND PRIME CHECK
    if choice == 1:

        n = input("Enter a positive integer: ")

        if not n.isdigit() or int(n) == 0:
            print("Invalid number! Enter a positive integer.")
            continue

        n = int(n)

        # Prime check
        if n == 1:
            print("1 is neither prime nor composite.")

        else:
            is_prime = True

            for i in range(2, n):
                if n % i == 0:
                    is_prime = False
                    break

            if is_prime:
                print(n, "is a Prime Number.")
            else:
                print(n, "is not a Prime Number.")

        # Prime factorization
        if n > 1:
            temp = n
            i = 2
            factors = []

            while i <= temp:
                if temp % i == 0:
                    factors.append(i)
                    temp = temp // i
                else:
                    i += 1

            print("Prime Factors:", factors)

    # OPTION 2: ARMSTRONG AND PALINDROME
    elif choice == 2:

        n = input("Enter a non-negative integer: ")

        if not n.isdigit():
            print("Invalid input! Enter a non-negative integer.")
            continue

        num = int(n)

        # Armstrong number check
        power = len(n)
        total = 0

        for digit in n:
            total += int(digit) ** power

        if total == num:
            print(num, "is an Armstrong Number.")
        else:
            print(num, "is not an Armstrong Number.")

        # Palindrome check using slicing
        if n == n[::-1]:
            print(num, "is a Palindrome Number.")
        else:
            print(num, "is not a Palindrome Number.")

    # OPTION 3: GCD AND LCM
    elif choice == 3:

        a = input("Enter first integer: ")
        b = input("Enter second integer: ")

        # Validate integer inputs (including negative numbers)
        def valid_integer(value):
            if value.startswith("-"):
                return value[1:].isdigit()
            return value.isdigit()

        if not valid_integer(a) or not valid_integer(b):
            print("Invalid input! Please enter integers only.")
            continue

        a = int(a)
        b = int(b)

        # GCD using Euclidean algorithm
        x = abs(a)
        y = abs(b)

        while y != 0:
            x, y = y, x % y

        gcd = x

        # LCM calculation
        if a == 0 or b == 0:
            lcm = 0
        else:
            lcm = abs(a * b) // gcd

        print("GCD =", gcd)
        print("LCM =", lcm)

    # OPTION 4: NUMERIC PYRAMID
    elif choice == 4:

        rows = input("Enter number of rows: ")

        if not rows.isdigit() or int(rows) == 0:
            print("Invalid input! Enter a positive number.")
            continue

        rows = int(rows)

        print("Numeric Pyramid:")

        for i in range(1, rows + 1):

            for j in range(1, i + 1):
                print(j, end=" ")

            print()

    # OPTION 5: PASS STATEMENT
    elif choice == 5:

        print("This option will be implemented in future.")
        pass

    # OPTION 6: EXIT
    elif choice == 6:

        print("Thank you! Program terminated.")
        break

    # INVALID CHOICE
    else:
        print("Invalid choice! Please select between 1 and 6.")
        continue
