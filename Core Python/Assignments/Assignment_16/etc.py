class Calculator:
    @staticmethod
    def is_even(no):
        if no%2==0:
            print("number is even")
        else:
            print("number is odd")
c=Calculator
Calculator.is_even(33)           
