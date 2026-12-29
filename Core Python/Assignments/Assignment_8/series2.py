#WAP to find sum of following series
#1!+2!+3!+4!+...+n
# def fact(n):
#     f=1
#     for i in range(1,n+1):
#         f*=i
#     print(f)

# fact(5)

def fun(n):
    f=1
    s=0
    for i in range(1,n+1):
        f*=i
        s+=f
    print(f'Sum is {s}')
n=int(input("Enter limit"))
fun(n)
