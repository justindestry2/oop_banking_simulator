class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"{self.name} deposited ${amount}")

    def withdraw(self, amount):

        if amount > self.balance:
            print("Insufficient funds!")

            overdraft = input("Do you wish to overdraft? (y/n): ")

            if overdraft.lower() == "y":
                self.balance -= amount
                print(f"{self.name} overdrafted ${amount}")
            else:
                print("Withdrawal cancelled.")

        else:
            self.balance -= amount
            print(f"{self.name} withdrew ${amount}")

    def show_balance(self):
        print(f"{self.name} has ${self.balance}")

def main():
    justin = BankAccount("Justin", 10000)
    while True:
        try:
            options = [1,2,3,4]
            print("1.Deposit\n 2. Withdraw\n 3. Show balance\n 4. Exit")
            choice = int(input("Please choose an option: "))
            if choice not in options:
                print("Please choose an option")
            elif choice == 4:
                justin.show_balance()
                break
            elif choice == 1:
                justin.deposit(int(input("Enter amount: ")))
            elif choice == 2:
                justin.withdraw(int(input("Enter amount: ")))
            elif choice == 3:
                justin.show_balance()
        except ValueError:
            print("Please choose a valid option")



#justin.show_balance()

if __name__ == "__main__":
    main()