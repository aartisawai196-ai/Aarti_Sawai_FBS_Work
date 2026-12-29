# b]n+n^2+n^3+n^4.....+n^n

n=int(input("Enter number"))
s=0
for i in range(1,n+1):
    s+=n**i
print("sum is :",s)