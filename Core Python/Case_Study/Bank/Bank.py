#Requirements

class BankAccount:

    def __init__(self,ano,aname):
        self.ano=ano
        self.aname=aname
        self.__bal=20000
    def deposit(self):
        amt=int(input("Enter Amount to deposit"))
        self.__bal+=amt
        print(f"Amount Deposited Successfully total amount is {self.__bal}")
    def withdraw(self):
        amt=int(input("Enter amount to withdraw"))
        if amt<self.__bal:
            self.__bal-=BankAccount.amt
            print(f"Amount Withdrawed Successfully total amount is {self.__bal}")

        else:
            print("Insufficient Bank Balance......!!!")

    def show(self):
        print(f"Available balance is {self.__bal}")

b=BankAccount(101,'Aarti')
b.deposit()
b.withdraw()
b.show()
    

