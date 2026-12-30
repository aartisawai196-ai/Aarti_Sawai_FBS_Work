#WAP to calculate factorial using recursion
def fun(n):
    if n==0:
        return 1

    return n*fun(n-1)

print(f'Factorial of a given number is :{fun(5)}')