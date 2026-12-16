# write a program to find factorial of given number by using Recursion

def factorial(num):
    i=1
    # for i in range(1,num+1):
    while i<=num:
        factorial(i*num)
        i+=1
print(factorial(5))
