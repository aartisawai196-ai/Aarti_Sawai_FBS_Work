#x-x2/3+x3/5-x4/7
x=int(input("Enter x:"))
n=int(input("Enter no of terms"))
s=0
for i in range(1,n+1):
    term=(x**i)/(2*i-1)

    if i%2==0:
        s-=term
    else:
        s+=term
print("sum is :",sum)