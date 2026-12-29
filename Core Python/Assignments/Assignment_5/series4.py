#a+a2/2+a3/3+a4/4+...+a10/10
a=int(input("Enter a:"))
t=0
for i in range(1,11):
    t+=(a**i)/i
print("sum is :",t)