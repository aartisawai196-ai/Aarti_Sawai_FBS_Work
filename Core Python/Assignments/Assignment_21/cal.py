# 1. Develop a simple calculator program that performs basic arithmetic operations (+,
# -, *, /) on two numbers provided by the user. The program should ask the user for
# the numbers and the operator. However, the program should handle the following
# exceptions:
# a. Invalid Number: If the user enters a number that is not valid, catch the
# exception and display an error message.
# b. Invalid Operator: If the user enters an operator other than "+", "-", "*", or
# "/", catch the exception and display an error message.
# c. Division by Zero: If the user tries to divide by zero, catch the exception and
# display an error message.
# Write a program that performs the requested arithmetic operation and
# handles the exceptions as described above.

try:
    num1=int(input("Enter number 1:"))
    num2=int(input("Enter number 2:"))
    operator=input("Enter operator +,-,*,/")
    if operator not in ['+','-','*','/']:
          raise Exception ("you've choosen Invalid Operator !!")
    
    if operator=='+':
            print(f'Addition is {num1+num2}')
    if operator=='-':
            print(f'Substraction is {num1-num2}')
    if operator=='*':
            print(f'Multiplication is {num1*num2}')
    if operator=='/':
            print(f'Division is {num1/num2}')


except ValueError as v:
    print("you've entered wrong input !!",v)
except ZeroDivisionError as z:
    print("you can't Divide by zeroo !!",z)

except Exception as e:
      print(e)


