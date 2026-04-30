class ATM:

    def __init__(self):
        self.balance = 5000  

    def check_balance(self):
        print(f"Current Balance: {self.balance}")

    def deposit(self):
        amount = float(input("Enter amount to deposit: "))

        if amount > 0:
            self.balance += amount
            print("Deposit successful.")
            self.check_balance()
        else:
            print("Invalid amount.")

    def withdraw(self):
        amount = float(input("Enter amount to withdraw: "))

        if amount <= 0:
            print("Invalid amount.")
        elif amount > self.balance:
            print("Insufficient balance.")
        else:
            self.balance -= amount
            print("Withdrawal successful.")
            self.check_balance()


atm = ATM()

while True:
    print("\n1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        atm.check_balance()

    elif choice == "2":
        atm.deposit()

    elif choice == "3":
        atm.withdraw()

    elif choice == "4":
        print("Thank you for using ATM.")
        break

    else:
        print("Invalid choice. Try again.")