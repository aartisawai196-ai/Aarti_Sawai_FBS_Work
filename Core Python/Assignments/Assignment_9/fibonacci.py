# n=5
# a=0
# b=1
# for i in range(n):
#     print(a,end=" ")
#     c=a+b
#     a=b
#     b=c

def fibo(n,a,b,cnt=0):
    if cnt==n:
        return
    print(a,end=" ")
    c=a+b
    return fibo(n,b,c,cnt+1)
fibo(10,0,1)