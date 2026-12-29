#WAP to find sum of following series
#1+2+3+4+...+n
def fun(n):
    s=0
    for i in range(1,n+1):
        s+=i
    print(f'Sum is {s}')
n=int(input("Enter limit"))
fun(n)
