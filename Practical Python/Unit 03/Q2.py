
# Q3.2 MULTI-ACCOUNT BANKING APPLICATION

class BankAccount:

    # Class variables
    total_accounts = 0
    interest_rate = 5.0

    def __init__(self, name, account_number, balance=0):

        self.name = name

        # Protected account number
        self._account_number = account_number

        # Private balance
        self.__balance = balance

        # Transaction history
        self.transaction_history = []

        BankAccount.total_accounts += 1

    # Deposit method
    def deposit(self, amount):

        if amount <= 0:
            print("Invalid deposit amount!")
            return

        self.__balance += amount

        self.transaction_history.append(
            "Deposited: " + str(amount)
        )

        print("Amount deposited successfully!")

    # Withdraw method
    def withdraw(self, amount):

        if amount <= 0:
            print("Invalid withdrawal amount!")

        elif amount > self.__balance:
            print("Insufficient balance! Overdraft not allowed.")

        else:
            self.__balance -= amount

            self.transaction_history.append(
                "Withdrawn: " + str(amount)
            )

            print("Withdrawal successful!")

    # Transfer method
    def transfer(self, receiver, amount):

        if amount <= 0:
            print("Invalid transfer amount!")

        elif amount > self.__balance:
            print("Insufficient balance!")

        else:
            self.__balance -= amount
            receiver.__balance += amount

            self.transaction_history.append(
                "Transferred: " + str(amount)
            )

            receiver.transaction_history.append(
                "Received: " + str(amount)
            )

            print("Transfer successful!")

    # Display account details
    def display(self):

        print("\nAccount Holder:", self.name)
        print("Account Number:", self._account_number)
        print("Balance:", self.__balance)
        print("Interest Rate:", BankAccount.interest_rate, "%")

    # Display transaction history
    def show_history(self):

        print("\nTransaction History:")

        if not self.transaction_history:
            print("No transactions available.")

        else:
            for transaction in self.transaction_history:
                print(transaction)

    # Class method to update interest rate
    @classmethod
    def update_interest_rate(cls, rate):

        if rate < 0:
            print("Invalid interest rate!")
        else:
            cls.interest_rate = rate
            print("Interest rate updated successfully!")

    # Static method to validate account number
    @staticmethod
    def validate_account_number(number):

        return number.isdigit() and len(number) == 10


# List to store multiple accounts
accounts = []


# Find account using account number
def find_account(number):

    for account in accounts:

        if account._account_number == number:
            return account

    return None


# Main Menu
while True:

    print("\n===== BANKING APPLICATION =====")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Transfer Money")
    print("5. Display Account Details")
    print("6. Transaction History")
    print("7. Update Interest Rate")
    print("8. Total Accounts")
    print("9. Exit")

    choice = input("Enter your choice: ")

    if not choice.isdigit():
        print("Invalid choice!")
        continue

    choice = int(choice)

    # Create Account
    if choice == 1:

        name = input("Enter account holder name: ")

        number = input("Enter 10-digit account number: ")

        if not BankAccount.validate_account_number(number):
            print("Invalid account number!")
            continue

        if find_account(number) is not None:
            print("Account number already exists!")
            continue

        try:
            balance = float(input("Enter opening balance: "))

            if balance < 0:
                print("Opening balance cannot be negative!")
                continue

        except ValueError:
            print("Enter a valid balance!")
            continue

        account = BankAccount(name, number, balance)

        accounts.append(account)

        print("Account created successfully!")

    # Deposit
    elif choice == 2:

        number = input("Enter account number: ")

        account = find_account(number)

        if account is None:
            print("Account not found!")
            continue

        try:
            amount = float(input("Enter deposit amount: "))
            account.deposit(amount)

        except ValueError:
            print("Invalid amount!")

    # Withdraw
    elif choice == 3:

        number = input("Enter account number: ")

        account = find_account(number)

        if account is None:
            print("Account not found!")
            continue

        try:
            amount = float(input("Enter withdrawal amount: "))
            account.withdraw(amount)

        except ValueError:
            print("Invalid amount!")

    # Transfer
    elif choice == 4:

        sender_number = input("Enter sender account number: ")
        receiver_number = input("Enter receiver account number: ")

        sender = find_account(sender_number)
        receiver = find_account(receiver_number)

        if sender is None or receiver is None:
            print("One or both accounts not found!")
            continue

        if sender is receiver:
            print("Cannot transfer to the same account!")
            continue

        try:
            amount = float(input("Enter transfer amount: "))
            sender.transfer(receiver, amount)

        except ValueError:
            print("Invalid amount!")

    # Display Account
    elif choice == 5:

        number = input("Enter account number: ")

        account = find_account(number)

        if account is not None:
            account.display()
        else:
            print("Account not found!")

    # Transaction History
    elif choice == 6:

        number = input("Enter account number: ")

        account = find_account(number)

        if account is not None:
            account.show_history()
        else:
            print("Account not found!")

    # Update Interest Rate
    elif choice == 7:

        try:
            rate = float(input("Enter new interest rate: "))
            BankAccount.update_interest_rate(rate)

        except ValueError:
            print("Invalid interest rate!")

    # Total Accounts
    elif choice == 8:

        print("Total Accounts Created:",
              BankAccount.total_accounts)

    # Exit
    elif choice == 9:

        print("Thank you for using Banking Application!")
        break

    else:
        print("Invalid choice! Please select 1 to 9.")
