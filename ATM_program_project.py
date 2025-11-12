import sys


class Atm:
    def __init__(self):
        self.pin = 12345
        self.balance = 15000
        self.menu()
    def menu(self):
        print("1. Check balance")
        print("2. Withdraw balance")
        print("3. Deposit balance")
        print("4. exit ")

        option = int(input('enter your option: '))
        if option == 1:
            self.check_balance()
        elif option == 2:
            self.Withdraw_balance()
        elif option == 3:
            self.deposit_balance()
        elif option == 4:
            sys.exit()

    def check_balance(self):
        input_pin = int(input('enter your pin : '))
        if input_pin == self.pin:
            print(f"your balance is {self.balance}")
        else:
            print('your pin is incorrect!')
        self.menu()

    def Withdraw_balance(self):
        input_pin = int(input('enter your pin : '))
        if input_pin == self.pin:
            input_balance = int(input('enter your withdraw balance: '))
            if input_balance <= self.balance:
               self.balance = self.balance - input_balance
               print(f"your updated balance is {self.balance}")
            else:
               print("you don't have that much balance!")
        else:
            print('your pin is incorrect!')
        self.menu()

    def deposit_balance(self):
        input_pin = int(input('enter your pin : '))
        if input_pin == self.pin:
            input_deposit = int(input('enter your deposit amount: '))
            self.balance = self.balance + input_deposit
            print(f"your updated balance is {self.balance}")
        else:
            print('your pin is incorrect!')
        self.menu()



sbi = Atm()