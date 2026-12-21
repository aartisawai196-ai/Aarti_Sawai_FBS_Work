from q2 import CustomError

try:
    num = int(input("Enter a number: "))

    if num < 0:
        raise CustomError("Negative number not allowed")

except CustomError as e:
    print(e)