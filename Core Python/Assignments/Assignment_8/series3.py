#WAP to find sum of following series
#1^1+2^2+3^3+4^4+...+n^n
def fun(n):
    p=1
    s=0
    for i in range(1,n+1):
            p=i**i
            s+=p
    print(f'Sum is {s}')
n=int(input("Enter limit"))
fun(n)

