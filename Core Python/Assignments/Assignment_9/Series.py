# 1. Write a program to find sum of following series using recursive functions:

# i. 1! + 2! + 3! + 4! +..... + n!
# Note : For fact and sum two recursive functions

def fact(n):
    if n==0:
        return 1
    return n * fact(n-1)

def add(no,s,temp=3):
    if no>temp:
        return s
    s+=fact(no)
    return add(no+1,s,temp)

print(add(1,0,4))