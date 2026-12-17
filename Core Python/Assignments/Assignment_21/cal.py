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


