#Requirements
# Q1. Bank Account Management
# एक BankAccount नावाची Class तयार कर.

# Requirements:
# 1. Account holder चे नाव आणि account number घ्यायचा.
# 2. Balance हा Private Variable असावा.
# 3. Deposit करण्यासाठी method तयार कर.
# 4. Withdraw करण्यासाठी method तयार कर.
# 5. Balance पेक्षा जास्त पैसे काढता येऊ नयेत.
# 6. Balance दाखवण्यासाठी method तयार कर.
# Concepts: Encapsulation, Constructor, Instance Variable.
# Q2. Student Management System
# एक Student Class तयार कर.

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
            self.__bal-=amt
            print(f"Amount Withdrawed Successfully total amount is {self.__bal}")

        else:
            print("Insufficient Bank Balance......!!!")

    def show(self):
        print(f"Available balance is {self.__bal}")

b=BankAccount(101,'Aarti')
b.deposit()
b.withdraw()
b.show()
    

