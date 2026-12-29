# c] find the sum of geometric series from 1 to n where the common ratio is 2
n=int(input("Enter number"))
s=0
t=1
for i in range(n):
    s+=t
    t*=2
print("sum is :",s)


