class BankAccount:

    def assign_values(self):
        self.name = input("Enter depositor name: ")
        self.account_number = input("Enter account number: ")
        self.account_type = input("Enter account type: ")
        self.balance = float(input("Enter initial balance: "))


    def deposit(self):
        amount = float(input("Enter amount to deposit: "))
        self.balance = self.balance + amount
        print("Amount deposited successfully.")


    def withdraw(self):
        amount = float(input("Enter amount to withdraw: "))

        if amount <= self.balance:
            self.balance = self.balance - amount
            print("Withdrawal successful.")
        else:
            print("Insufficient balance!")


    def display(self):
        print("\n----- Account Details -----")
        print("Name:", self.name)
        print("Account Number:", self.account_number)
        print("Account Type:", self.account_type)
        print("Balance:", self.balance)



b = BankAccount()

b.assign_values()
b.deposit()
b.withdraw()
b.display()
