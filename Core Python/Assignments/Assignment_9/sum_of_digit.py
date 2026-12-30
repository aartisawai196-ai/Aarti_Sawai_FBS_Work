# 7. Write a program to find sum of digits using recursion.

def fun(n,s=0):
    if n==0:
        return s

    d=n%10
    return fun(n//10,s+d)

print(fun(123))